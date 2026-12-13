"""Separate consent per entry. Only AIOS Coding gates own native client files."""

from contextlib import ExitStack
import copy
import os
from pathlib import Path
import shlex
import subprocess
import sys
import tempfile

from client_mapping import host_mapping, prerequisites, registry_routes, runtime_program
from module_contract import command_args, python_operands, python_program, require, script_argument
import package_inventory as inventory


def entry(state, selection):
    module, group, name = selection
    require(module in state.get("activation", {}) and name in state["activation"][module].get(group, {}),
            "Unknown installed entry")
    contract = state["manifest"]["modules"][module]["contract"]
    return next(item for item in contract[group] if item["id"] == name)


def setup_args(item):
    """Only direct scripts and literal Python code can be bound before launch."""
    args = command_args(item)
    if python_program(args[0]):
        # A module name (-m) would be resolved by a new interpreter after verification.
        script, literal = python_operands(args)
        require(script is not None or literal is not None,
                "Use a direct Python script or literal -c code for setup")
    return args


def proposal(old, selection, action):
    module, group, name = selection
    item = entry(old, selection)
    new = copy.deepcopy(old)
    status = new["activation"][module]
    enabled = action == "activate"
    require(status[group][name] != enabled, "Entry is already in the requested state")
    contract = old["manifest"]["modules"][module]["contract"]
    if enabled:
        if group == "setup":
            setup_args(item)
        prerequisites({module: contract}, old["clients"], [])
        if group != "setup":
            require(all(status["setup"].values()), f"{module}: finish setup before enabling {group}/{name}")
        if group in ("hooks", "statuslines"):
            routes, skipped = registry_routes(contract, old["clients"], group, item)
            require(routes, "No supported variant. " + ", ".join(skipped))
            if group == "hooks" and item["event"] in ("before-edit", "before-commit"):
                require(not skipped, "Unsupported hook event. " + ", ".join(skipped))
        if group == "jobs":
            require(item["client"] in old["clients"], "Job client not installed")
    elif group == "setup":
        require(not inventory.dependents_enabled(status),
                "Disable dependent entries first")
    status[group][name] = enabled
    return new


def describe(state, selection):
    module, group, name = selection
    item = entry(state, selection)
    print(f"Register: {module} {group}/{name}")
    if group == "setup" and state["activation"][module][group][name]:
        args = setup_args(item)
        print("Execute setup in the installed module:", shlex.join(args))
        if python_program(args[0]):
            print("Isolated Python (-I -B). No automatic imports from the working directory.")
        print("Review and trust the command first. Undo covers AIOS files, not external command effects.")
    elif module == "aios-coding" and group == "hooks":
        print("Install or remove native PreToolUse settings. No Git configuration changes.")
        print("Only dedicated, previously vacant settings files. Verify trust and coverage in each client.")
    else:
        if group in ("hooks", "statuslines"):
            contract = state["manifest"]["modules"][module]["contract"]
            routes, skipped = registry_routes(contract, state["clients"], group, item)
            for client, events in routes.items():
                print(f"{client}: {', '.join(events)}")
            for message in skipped:
                print("Warning:", message)
        print("Local registry only. No client, scheduler, job, hook or MCP server will be started.")


def setup_needed(action, selection):
    return action == "activate" and selection and selection[1] == "setup"


# The child cannot import even the installer from a mutable source directory.
# Only this already loaded code and the isolated interpreter's standard library
# run before the verified program. The caller supplies private copies of the approved script bytes.
_CHECKED_START = """
import hashlib, json, os, sys
spec = json.load(sys.stdin)
here = os.stat(".")
if [here.st_dev, here.st_ino] != spec["directory"] or not os.path.samefile(".", spec["cwd"]):
    raise SystemExit(90)
for path, (expected, digest) in spec["files"].items():
    fd = os.open(path, os.O_RDONLY | os.O_NOFOLLOW | os.O_NONBLOCK)
    with os.fdopen(fd, "rb") as source:
        info = os.fstat(fd)
        stamp = [info.st_dev, info.st_ino, info.st_mtime_ns, info.st_size, info.st_mode,
                 info.st_uid, info.st_gid, info.st_nlink, getattr(info, "st_birthtime_ns", 0)]
        if stamp != expected or hashlib.sha256(source.read()).hexdigest() != digest:
            raise SystemExit(91)
if not os.path.samefile(".", spec["cwd"]):
    raise SystemExit(92)
os.execv(spec["argv"][0], spec["argv"])
"""


# Python's usual script name and argv are useful even when its bytes are read by descriptor.
_PYTHON_SCRIPT = """
import os, sys
fd = int(sys.argv[1])
sys.argv = sys.argv[2:]
__file__ = os.path.abspath(sys.argv[0])
with os.fdopen(fd, 'rb') as source:
    code = compile(source.read(), __file__, 'exec')
exec(code)
"""


def bind_inputs(args, cwd, files, backup, handles):
    """An open handle to an installed inode alone would still allow edits in place."""
    operand = script_argument(args)
    _, literal = python_operands(args)
    argv = [runtime_program(args[0], host_mapping()), *args[1:]]
    descriptors = {}
    for index, value in enumerate(args[1:], 1):
        if index == literal:
            continue
        relative = Path(value).as_posix()
        if index == operand:
            require(relative in files, "Setup program is not an installed file")
        if relative not in files or (index != operand and "/" not in value and "." not in value):
            continue
        stamp, digest = files[relative]
        path = cwd / relative
        require(inventory.token(path) == stamp, "Setup file was replaced")
        data, key = inventory.read_snapshot(path, None, private=True)
        require(list(key) == stamp[:4] and inventory.digest(data) == digest, "Changed setup input")
        stream = handles.enter_context(tempfile.TemporaryFile(dir=backup))
        stream.write(data)
        stream.seek(0)
        descriptors[index] = stream.fileno()
        argv[index] = f"/dev/fd/{stream.fileno()}"
    if python_program(args[0]):
        if operand is not None:
            argv[operand:] = ["-c", _PYTHON_SCRIPT, str(descriptors[operand]), args[operand], *argv[operand + 1:]]
        argv[1:1] = ["-I", "-B"]
    return argv, tuple(descriptors.values())


def run_setup(state, selection, controls, steps, backup):
    """Run only the explicitly previewed setup step, without a shell or inherited secret values."""
    module, _, name = selection
    args = setup_args(entry(state, selection))
    cwd = Path(state["paths"]["runtime"]) / "modules" / module
    files = {str(Path(step["path"]).relative_to(cwd)): [step["identity"], step["before"]["sha256"]]
             for step in steps if cwd in Path(step["path"]).parents}
    env = {"HOME": state["home"], "PATH": os.environ.get("PATH", os.defpath),
           "PYTHONDONTWRITEBYTECODE": "1"}
    loader = [sys.executable, "-I", "-B", "-S", "-c", _CHECKED_START]
    try:
        with ExitStack() as handles:
            argv, descriptors = bind_inputs(args, cwd, files, backup, handles)
            spec = {"cwd": str(cwd), "directory": controls["directories"][str(cwd)],
                    "files": files, "argv": argv}
            process = subprocess.run(loader, cwd=cwd, pass_fds=descriptors, input=inventory.encoded(spec),
                                     stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, timeout=300, env=env)
    except (OSError, subprocess.TimeoutExpired) as error:
        raise inventory.BestandError(f"Setup failed: {module}/{name}. Check effects before rollback") from error
    require(process.returncode == 0, f"Setup failed: {module}/{name}. Dependent entries remain off")
