#!/usr/bin/env python3
"""Build an isolated, unpublished AIOS runtime test package."""

import argparse
import hashlib
import json
import os
from pathlib import Path
import stat
from types import SimpleNamespace
import sys
import tempfile

import languages
from prepare_client import PreparationError, destination_path, generated_core
from setup_profile import exclusive_rename
from check_config import ConfigurationError
from package_rules import SCRIPT_NAMES
import module_sources
import module_layout
from module_contract import ContractError


PACKAGE = Path(__file__).resolve().parent.parent


class BuildError(ValueError):
    pass


def identity(info):
    return (info.st_dev, info.st_ino, info.st_mtime_ns, info.st_size)


def open_directory(name, parent_fd=None):
    try:
        return os.open(name, os.O_RDONLY | os.O_DIRECTORY | os.O_NOFOLLOW, dir_fd=parent_fd)
    except OSError as error:
        raise BuildError(f"Package source folder unsafe or not readable: {name}") from error


def read_relative(package_fd, relative, expected):
    parent_fd = os.dup(package_fd)
    try:
        for component in relative.parts[:-1]:
            next_fd = open_directory(component, parent_fd)
            os.close(parent_fd)
            parent_fd = next_fd
        try:
            file_fd = os.open(relative.name, os.O_RDONLY | os.O_NOFOLLOW | os.O_NONBLOCK, dir_fd=parent_fd)
        except OSError as error:
            raise BuildError(f"Package source file unsafe or not readable: {relative}") from error
        try:
            before = os.fstat(file_fd)
            if not stat.S_ISREG(before.st_mode) or before.st_nlink != 1 or identity(before) != expected:
                raise BuildError(f"Package source file changed after inventory: {relative}")
            with os.fdopen(os.dup(file_fd), "rb") as stream:
                data = stream.read()
            if identity(os.fstat(file_fd)) != expected:
                raise BuildError(f"Package source file changed while reading: {relative}")
            return data
        finally:
            os.close(file_fd)
    finally:
        os.close(parent_fd)


def source_snapshot(language=languages.DEFAULT, *, roots=None, clients=("claude-code", "codex")):
    """Check all declared languages and return only the selected runtime layout."""
    languages.get(language)
    if roots is None:
        roots = {"kern": str(PACKAGE)}
    reader = SimpleNamespace(identity=identity, open_directory=open_directory, read_relative=read_relative)
    try:
        return module_sources.collect(reader, PACKAGE, language, roots, clients)
    except (ContractError, OSError, UnicodeError, KeyError, ValueError) as error:
        raise BuildError(f"Invalid module package: {error}") from error


def package_contents(snapshot, language=languages.DEFAULT):
    lang = languages.get(language)
    contents = {relative: data for relative, (data, _identity) in snapshot.items()}
    core = contents[Path(lang.core_path)]
    generated = generated_core(core, lang.code).encode("utf-8")
    if len(generated.decode()) > 12000:
        raise BuildError("Generated rule exceeds 12000 characters")
    contents[Path("AGENTS.md")] = generated
    contents[Path("CLAUDE.md")] = generated
    entries = [{"path": path.as_posix(), "sha256": hashlib.sha256(data).hexdigest(),
                "owner": snapshot.owners.get(path.as_posix(), "kern")} for path, data in sorted(contents.items())]
    manifest = {"schema_version": 2, "version": snapshot.contracts["kern"]["version"], "language": lang.code,
                "modules": module_layout.selection(snapshot.contracts, lang.code), "files": entries}
    contents[Path("paket.json")] = manifest_bytes(manifest)
    return contents


def manifest_bytes(manifest):
    return (json.dumps(manifest, ensure_ascii=False, sort_keys=True, indent=2) + "\n").encode()


def write_bytes_private(path, data):
    fd = os.open(path, os.O_WRONLY | os.O_CREAT | os.O_EXCL | getattr(os, "O_NOFOLLOW", 0), 0o600)
    with os.fdopen(fd, "wb") as stream:
        stream.write(data)


def build(destination, contents):
    staged = Path(tempfile.mkdtemp(prefix=".aios-paket-", dir=destination.parent))
    # mkdtemp creates a private directory. Never remove by name after publication
    # or failure: the path or its contents may now belong to another writer.
    for relative, data in sorted(contents.items()):
        target = staged / relative
        target.parent.mkdir(mode=0o700, parents=True, exist_ok=True)
        write_bytes_private(target, data)
    destination_path(str(destination))
    exclusive_rename(staged, destination)


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--destination", required=True, help="New absolute folder for the local test package")
    parser.add_argument("--language", choices=languages.CODES, default=languages.DEFAULT,
                        help="Language of rules and skills (default de)")
    parser.add_argument("--apply", action="store_true")
    args = parser.parse_args(argv)
    lang = languages.get(args.language)
    try:
        destination = destination_path(args.destination)
        snapshot = source_snapshot(lang.code)
        contents = package_contents(snapshot, lang.code)
        print(f"Test package: {destination}")
        print(f"Version: {snapshot.contracts['kern']['version']}, language: {lang.code}, files: {len(contents)}")
        print(f"Source: {lang.source}/ as {lang.root}/ and {len(SCRIPT_NAMES)} selected runtime scripts")
        print("No installation or client integration.")
        if not args.apply:
            print("Preview. No files created.")
            return 0
        try:
            answer = input("Build the package? Type exactly 'yes': ").strip()
        except EOFError:
            answer = ""
        if answer != "yes":
            print("Cancelled. No files created.")
            return 0
        if source_snapshot(lang.code) != snapshot:
            raise BuildError("Source files changed after the preview")
        build(destination, contents)
        print(f"Test package built: {destination}")
        return 0
    except (BuildError, PreparationError, ConfigurationError, OSError, UnicodeError, KeyError) as error:
        print(f"Package build stopped: {error}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    sys.exit(main())
