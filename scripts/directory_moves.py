"""Reversible creation and retirement of empty directories, keyed by stable identity."""

import os
from pathlib import Path

import safe_files
from operation_proof import ensure, owners, validate_directories
from transaction import directory_id, make_folder


def slot(base, controls, raw):
    return base / "folders" / str(sorted(controls["directories"]).index(raw))


def prepare(base, controls):
    make_folder(base / "folders")
    staged = {}
    for raw, original in controls["directories"].items():
        if original is None:
            folder = slot(base, controls, raw)
            make_folder(folder)
            staged[raw] = directory_id(folder)
    return staged


def identity(path):
    try:
        return directory_id(path)
    except FileNotFoundError:
        return None


def empty(path):
    fd = safe_files.directory(path)
    try:
        return not os.listdir(fd)
    finally:
        os.close(fd)


def state(base, controls, journal):
    validate_directories(controls, journal)
    actual = {}
    known = owners(controls)
    for raw, expected in controls["directories"].items():
        live = identity(raw)
        if raw in known:
            held = slot(base, controls, raw)
            parked = identity(held)
            ensure((live, parked) in ((known[raw], None), (None, known[raw])),
                   f"Directory replaced during operation: {raw}")
            if parked:
                ensure(empty(held), f"New content in reserved directory: {raw}")
        else:
            ensure(live == expected, f"Foreign directory changed: {raw}")
        actual[raw] = live
    return actual


def transfer(source, destination, expected):
    src, old = safe_files.parent(source)
    try:
        dst, new = safe_files.parent(destination)
        try:
            safe_files.assert_directory_at_path(source.parent, src)
            safe_files.assert_directory_at_path(destination.parent, dst)
            ensure(directory_id(source) == expected and empty(source), f"Changed directory: {source}")
            safe_files.exclusive_move_at(src, old, dst, new)
            if identity(destination) != expected or not empty(destination):
                # If the original name has been occupied, preserve both objects.
                safe_files.exclusive_move_at(dst, new, src, old)
                raise ValueError(f"Directory changed during capture: {source}")
            os.fsync(src)
            os.fsync(dst)
        finally:
            os.close(dst)
    finally:
        os.close(src)


def ensure_parents(base, controls, expected, required):
    known = owners(controls)
    for raw in sorted(required, key=lambda path: len(Path(path).parts)):
        if expected[raw] is None:
            ensure(raw in known, "Missing foreign parent")
            transfer(slot(base, controls, raw), Path(raw), known[raw])
            expected[raw] = known[raw]


def retire(base, controls, expected, wanted, journal):
    known = owners(controls)
    for raw in sorted(known.keys() - wanted, key=lambda path: -len(Path(path).parts)):
        if expected[raw] is not None and empty(raw):
            transfer(Path(raw), slot(base, controls, raw), known[raw])
            expected[raw] = None
    journal["removed"] = {raw: stamp for raw, stamp in known.items() if expected[raw] is None}
