"""Fixed file boundary for package builds and runtime status checks."""

from pathlib import PurePosixPath

import languages


PRE_MODULE_SCRIPT_NAMES = (
    "languages.py", "setup_profile.py", "profile_transfer.py", "check_config.py", "check_register.py",
    "setup_status.py", "safe_files.py", "package_rules.py", "package_inventory.py",
)
SCRIPT_NAMES = PRE_MODULE_SCRIPT_NAMES + (
    "module_contract.py", "module_layout.py", "client_mapping.py", "operation_proof.py",
)
MAPPING_FILES = ("mapping/modul.schema.json", "mapping/claude-code.json", "mapping/codex.json",
                 "mapping/darwin.json", "mapping/linux.json")
# Runtime scripts of package versions up to 0.1.7-dev. Accepted only when an
# installed manifest is read, so that an update can remove them as owned files.
LEGACY_SCRIPT_NAMES = (
    "einrichten.py", "profil_transfer.py", "pruefe_konfiguration.py", "pruefe_register.py",
    "einrichtungsstatus.py", "sichere_dateien.py", "paketregeln.py", "paketbestand.py",
)
PRIVATE_FILES = {"auth.json", "secrets.env", ".netrc", ".npmrc", ".pypirc", "profil.md", "projekte.md", "pfade.json", "profile.md", "projects.md", "paths.json",
                 "credentials.json", "secrets.json", "id_rsa", "id_ed25519"}
PRIVATE_DIRS = {".git", ".local", ".ssh", ".aws", ".gnupg", ".claude", ".codex", ".agents", "profil", "profile", "projekt", "project", "projects", "projekte", "kunden", "zustand",
                "state", "wissen", "knowledge", "ergebnisse", "output", "journal", "journals", "archive",
                "archives", "secrets", "credentials"}
SECRET_SUFFIXES = {".pem", ".key", ".p12", ".pfx"}


def templates(language=languages.DEFAULT):
    lang = languages.get(language)
    return {lang.runtime_path(raw) for raw in lang.template_files}


def template_dirs(language=languages.DEFAULT):
    lang = languages.get(language)
    return {lang.runtime_path(raw) for raw in lang.template_dirs}


def valid_relative(raw):
    return (isinstance(raw, str) and bool(raw) and not raw.startswith("/") and "\\" not in raw and
            all(part not in ("", ".", "..") for part in raw.split("/")) and
            not any(ord(char) < 32 or ord(char) == 127 for char in raw))


def _safe_part(part):
    lower = part.lower()
    return (not lower.endswith(".env") and not lower.lstrip(".").startswith(("credentials.", "secrets."))
            and lower not in (".credentials", ".secrets") and not (lower.startswith(".env") and lower != ".env.example") and
            lower not in PRIVATE_FILES and PurePosixPath(lower).suffix not in SECRET_SUFFIXES)


def allowed_source(raw, directory=False, core=False):
    """Check all segments, including ancestors, before opening any candidate."""
    if not valid_relative(raw):
        return False
    parts = raw.split("/")
    exempt = set()
    if core and parts[0] in languages.CODES:
        lang = languages.get(parts[0])
        if not directory and raw in {f"{lang.code}/{name}" for name in lang.template_files}:
            return True
        exempt = {f"{lang.code}/{name}" for name in lang.template_dirs}
    for index, part in enumerate(parts):
        current = "/".join(parts[:index + 1])
        if not _safe_part(part) or (part.lower() in PRIVATE_DIRS and current not in exempt):
            return False
        if any(current.startswith(template + "/") for template in exempt):
            return False
        if part.lower().startswith(".env") and (directory or index != len(parts) - 1 or not core):
            return False
    return True


def allowed_directory(raw, language=languages.DEFAULT):
    lang = languages.get(language)
    if not valid_relative(raw) or not raw.startswith(lang.root + "/"):
        return False
    return allowed_source(lang.code + raw[len(lang.root):], directory=True, core=True)


def allowed_file(raw, language=languages.DEFAULT, legacy_scripts=False):
    lang = languages.get(language)
    if not valid_relative(raw):
        return False
    if raw in ("AGENTS.md", "CLAUDE.md", "modules/kern/modul.json", "modules/kern/capabilities.json",
               "modules/kern/tools/skill_builder.py"):
        return True
    if raw.startswith("scripts/"):
        name = raw[len("scripts/"):]
        return name in SCRIPT_NAMES + MAPPING_FILES or (legacy_scripts and name in LEGACY_SCRIPT_NAMES)
    return (raw.startswith(lang.root + "/") and
            allowed_source(lang.code + raw[len(lang.root):], core=True))


def allowed_old_file(raw, language, legacy_scripts):
    """Version 1 manifests have no module directories or adapter files."""
    lang = languages.get(language)
    if not valid_relative(raw):
        return False
    if raw.startswith(lang.old_root + "/"):
        return allowed_file(lang.root + raw[len(lang.old_root):], language)
    return (raw in ("AGENTS.md", "CLAUDE.md") or raw in
            {"scripts/" + name for name in PRE_MODULE_SCRIPT_NAMES + (LEGACY_SCRIPT_NAMES if legacy_scripts else ())})
