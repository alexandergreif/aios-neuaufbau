"""Read local module directories using descriptor-bound, identity-checked operations."""

import os
from pathlib import Path
import re
import stat

from package_inventory import read_snapshot
from client_mapping import prerequisites
import module_contract as contract
from module_contract import require
import module_layout as layout
from package_rules import allowed_source, SCRIPT_NAMES, MAPPING_FILES
import safe_files


class Snapshot(dict):
    """Runtime inputs plus all checked source files (including inactive translations)."""

    def __init__(self):
        super().__init__()
        self.source_files = {}
        self.contracts = {}
        self.owners = {}
        self.warnings = []
        self.description_sizes = {}
        self.roots = {}

    def add(self, path, owner, value):
        require(path not in self.owners, f"Duplicate target: {path}")
        self.owners[path] = owner
        self[Path(path)] = value

    def __eq__(self, other):
        return isinstance(other, Snapshot) and dict.__eq__(self, other) and self.__dict__ == other.__dict__

    def __ne__(self, other):
        return not self == other


def discover(package, sources, selected):
    """Consider only explicitly provided roots. Never look for modules in the user's home."""
    roots = [package] + [Path(path) for path in sources]
    names = {}
    seen = set()
    for root in roots:
        require(root.is_absolute() and ".." not in root.parts and not str(root).startswith("//") and
                root != Path("/"), "Invalid source path")
        fd = safe_files.directory(root / "module")
        try:
            token = os.fstat(fd)
            require((token.st_dev, token.st_ino) not in seen, "Duplicate module source")
            seen.add((token.st_dev, token.st_ino))
            classes = set()
            for name in sorted(os.listdir(fd)):
                if name in (".DS_Store", "__pycache__"):
                    continue
                require(re.fullmatch(r"[a-z0-9]+(?:-[a-z0-9]+)*", name), "Invalid module directory")
                info = os.stat(name, dir_fd=fd, follow_symlinks=False)
                require(stat.S_ISDIR(info.st_mode), "Unsafe module directory")
                require(name not in names, f"Duplicate module ID: {name}")
                names[name] = str(root)
                # Read only the declaration of an unselected neighbour. An unclear
                # license or an incomplete payload there cannot select that module.
                declaration = contract.parse(read_snapshot(root / "module" / name / "modul.json", private=True)[0])
                require(isinstance(declaration, dict) and declaration.get("id") == name, "Inconsistent source ID")
                category = declaration.get("class")
                require(category in ("A", "B", "C"), "Invalid module class")
                classes.add(category)
            require(len(classes) <= 1, "Different classes in the same source")
            safe_files.assert_directory_at_path(root / "module", fd)
        finally:
            os.close(fd)
    require(names.get("kern") == str(package), "Core missing from confirmed source")
    require(set(selected) <= names.keys(), "Selected module is missing")
    return {name: names[name] for name in sorted(set(selected) | {"kern"})}


def enumerate_files(fd, module, relative, inventory, reader):
    for name in sorted(os.listdir(fd)):
        source = relative / name
        raw = source.as_posix()
        info = os.stat(name, dir_fd=fd, follow_symlinks=False)
        require(not stat.S_ISLNK(info.st_mode), f"Symlink in module source: {source}")
        is_dir = stat.S_ISDIR(info.st_mode)
        if name == "__pycache__" and is_dir or name == ".DS_Store" and stat.S_ISREG(info.st_mode):
            continue
        if name.casefold() == "tests" and is_dir:
            require(module != "kern", "Core tests belong outside the module")
            continue
        require(allowed_source(raw, directory=is_dir, core=module == "kern"),
                f"Private runtime data in module source: {raw}")
        if is_dir:
            child = reader.open_directory(name, fd)
            try:
                require(reader.identity(os.fstat(child)) == reader.identity(info), "Changed source directory")
                enumerate_files(child, module, source, inventory, reader)
            finally:
                os.close(child)
        else:
            require(stat.S_ISREG(info.st_mode) and info.st_nlink == 1, f"Unsafe file in module source: {raw}")
            inventory[raw] = reader.identity(info)


def read_module(reader, name, root):
    base = Path(root) / "module" / name
    fd = safe_files.directory(base)
    try:
        index = {}
        enumerate_files(fd, name, Path(), index, reader)
        require("modul.json" in index, f"Missing modul.json for {name}")
        layout.unique_paths(index)
        files = {path: (reader.read_relative(fd, Path(path), token), token)
                 for path, token in index.items()}
        safe_files.assert_directory_at_path(base, fd)
        for raw, (data, _) in files.items():
            if raw.lower().endswith(".env.example"):
                require(all(not line.strip() or line.lstrip().startswith("#") or
                            re.fullmatch(r"[A-Z_][A-Z_0-9]*=", line) for line in data.decode().splitlines()),
                        "Only empty variables are permitted in environment templates")
        return files
    finally:
        os.close(fd)


def add_installer(reader, package, result):
    fd = safe_files.directory(package / "scripts")
    try:
        for name in SCRIPT_NAMES + MAPPING_FILES:
            parent = fd if "/" not in name else reader.open_directory("mapping", fd)
            try:
                info = os.stat(Path(name).name, dir_fd=parent, follow_symlinks=False)
                require(stat.S_ISREG(info.st_mode) and info.st_nlink == 1, f"Unsafe installer file: {name}")
                token = reader.identity(info)
                result.add("scripts/" + name, "kern", (reader.read_relative(fd, Path(name), token), token))
            finally:
                if parent != fd:
                    os.close(parent)
        safe_files.assert_directory_at_path(package / "scripts", fd)
    finally:
        os.close(fd)


def collect(reader, package, language, roots, clients):
    result = Snapshot()
    result.roots = roots
    schema = contract.mapping("modul.schema")
    for name, root in sorted(roots.items()):
        files = read_module(reader, name, root)
        result.source_files[name] = files
        result.contracts[name] = contract.validate(contract.parse(files["modul.json"][0]), name, schema)
    modules = result.contracts
    contract.validate_selection(modules, roots, clients)
    catalog = contract.parse(result.source_files["kern"]["capabilities.json"][0])
    contract.capabilities(catalog, modules)
    points = layout.active_points(modules)
    for name, module in modules.items():
        lang = layout.effective(module, language)
        if lang != language:
            result.warnings.append(f"{name}: {language} unavailable, using {lang}")
        files = result.source_files[name]
        targets = layout.check_files(module, files, lang, points, result.warnings)
        for source, target in targets.items():
            if target:
                result.add(target, name, files[source])
    result.description_sizes = layout.context(modules, result.source_files, clients, language, result.warnings)
    prerequisites(modules, clients, result.warnings)
    add_installer(reader, package, result)
    layout.unique_paths(result.owners)
    return result
