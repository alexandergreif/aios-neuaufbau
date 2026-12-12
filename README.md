# AIOS

AIOS shares core rules, profile templates and skills between Claude Code and Codex. This branch is a **development build for isolated test profiles**. Production migration requires a separate decision. [Deutsche Anleitung](README.de.md)

| Language | Core source | Runtime location |
| --- | --- | --- |
| English | `module/kern/en/` | `modules/kern/en/` |
| German, authoritative | `module/kern/de/` | `modules/kern/de/` |

The [core contract](module/kern/modul.json) lists the version, 20 skills in each language, required tools, capabilities, licenses and extension points. An installation selects one language. Additional modules can use a fallback language, shown in the preview.

## Try the isolated test suite

Use a complete Git checkout with history, Python 3.9 or newer and a filesystem supporting exclusive rename. From the repository root run

```sh
sh pruefungen/umbau-aios-coding/schritt-3/testprofil.sh
```

The [test runner](pruefungen/umbau-aios-coding/schritt-3/testprofil.sh) copies the source into a temporary directory, sets an isolated home and uses synthetic profiles. Tests cover installation, updates from earlier layouts, conflict handling and recovery across processes. They do not start models, services or scheduled jobs. Live agent mappings and native client acceptance remain open.

## Install into a disposable profile

In an isolated environment, run `sh install.sh --home "$TEST_HOME"` with an absolute path to the disposable home. Choose English or German and one or both clients. Confirm the profile and then the installation preview separately with `yes`. Setup creates a private, empty environment file. Keep credentials outside the checkout and runtime.

For an existing English test profile set `CONFIG="$TEST_HOME/aios-profile/paths.json"`. Use `pfade.json` for German. These commands are read-only.

```sh
python3 -B scripts/setup_status.py --config "$CONFIG" --home "$TEST_HOME" --json
python3 -B scripts/update.py --config "$CONFIG" --home "$TEST_HOME" --source "$MODULE_SOURCE" --module demo
python3 -B scripts/uninstall.py --config "$CONFIG" --home "$TEST_HOME" --module demo
```

Set `MODULE_SOURCE` to a local root containing `module/demo/modul.json`. Review the paths and ownership before adding `--apply` and confirming. Omitting `--module` from uninstall selects the entire installation. After interruption, preview `scripts/recover.py` with the same profile and either `--resume` or `--rollback`. If an object has changed, investigate the conflict before proceeding. Keep the profile and the backups.

See the [installer reference](docs/installer.md), [step 3 evidence](pruefungen/umbau-aios-coding/schritt-3-uebergabe.md) and [project status](.aios/PLAN.md) in German. The [older diagrams](docs/praesentation/README.md) describe the pre-module layout.
