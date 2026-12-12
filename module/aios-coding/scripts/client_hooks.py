"""Translate documented PreToolUse payloads. Never evaluate shell syntax or issue a Git write."""
import json
import os
from pathlib import Path
import re
import shlex
import subprocess
import sys

import gates
from paths import local, require
from repository import NoProject, Repository


def patch_paths(text):
    lines = text.strip().splitlines()
    require(len(lines) > 2 and lines[0] == "*** Begin Patch" and lines[-1] == "*** End Patch",
            "Unrecognized patch envelope")
    paths = []
    for line in lines[1:-1]:
        if line.startswith("*** ") and line != "*** End of File":
            match = re.fullmatch(r"\*\*\* (?:Add File|Update File|Delete File|Move to): (.+)", line)
            require(match, "Unknown patch entry")
            paths.append(match[1])
    require(paths, "No patch paths")
    return paths


def writing(repo, cwd, name, payload):
    if name == "apply_patch":
        paths = patch_paths(payload.get("command", payload.get("patch", "")))
    else:
        paths = [payload.get("notebook_path" if name == "NotebookEdit" else "file_path")]
    relative = []
    for path in paths:
        require(isinstance(path, str) and path and "\0" not in path, "Missing write path")
        raw = cwd / path
        require(raw.is_relative_to(repo.root), "Write outside the marked repository")
        # A symlink before '..' changes the real destination. Check the
        # disappearing path before reducing it, without following its links.
        parts = []
        for component in raw.relative_to(repo.root).parts:
            if component == "..":
                require(parts, "Write outside the marked repository")
                local(repo.root, "/".join(parts))
                parts.pop()
            else:
                parts.append(component)
        relative.append("/".join(parts))
    gates.implementation(repo, relative)


def commit_options(args):
    # Only options that keep the verified index and the same parent(s).
    values = {"-m", "--message", "-F", "--file", "--author", "--date", "--cleanup"}
    switches = {"--quiet", "-q", "--verbose", "-v", "--no-edit", "--edit", "-e", "--signoff", "-s",
                "--allow-empty", "--allow-empty-message", "--no-gpg-sign", "-S", "--gpg-sign"}
    pos = 0
    while pos < len(args):
        arg = args[pos]
        pos += 1
        if arg in values:
            require(pos < len(args), "Missing commit argument")
            pos += 1
        elif arg not in switches and not (arg.startswith("--") and "=" in arg and
                                          arg.partition("=")[0] in values | {"--gpg-sign"}):
            raise ValueError("Commit only the prepared index. Unsupported option or path: " + arg)


def git_operation(cwd, tokens):
    """Find a direct operation. An operand of log or grep is not a subcommand."""
    operations = {"commit", "merge", "pull"}
    if not any(token in operations for token in tokens):
        return None
    dirs = []
    extra = False
    while tokens:
        option = tokens[0]
        if option.startswith("-C") and len(tokens) >= 2:
            dirs.append(option[2:] or tokens[1])
            tokens = tokens[1 if option[2:] else 2:]
        elif option in ("--no-pager", "-P", "--paginate", "-p", "--no-optional-locks"):
            extra = True
            tokens = tokens[1:]
        else:
            break
    if not tokens or (tokens[0] not in operations and not tokens[0].startswith("-")):
        return None
    here = cwd
    try:
        for directory in dirs:
            here = (here / directory).resolve(strict=True)
            if not here.is_dir():
                raise NotADirectoryError(directory)
    except (OSError, RuntimeError):
        # A shell expansion cannot be resolved here. Never evaluate it.
        require(not Repository(cwd).mode(), "Use a literal Git working directory")
        return None
    repo = Repository(here)
    if not repo.mode():
        return None
    require(not extra, "Use direct git commit or prepare a merge without committing")
    return repo, tokens


def git_positions(words):
    """Distinguish a program name from an argument, without evaluating shell code."""
    # A launcher, an assignment or a leading redirection makes the position
    # ambiguous. Still inspect such calls so they cannot pass as plain commits.
    prefixes = {"!", "{", "if", "elif", "then", "else", "do", "while", "until", "coproc",
                "command", "builtin", "exec", "env", "time", "sudo", "doas", "nice", "nohup",
                "timeout", "xargs", "find", "setsid", "noglob", "nocorrect"}
    first = True
    ambiguous = False
    for index, word in enumerate(words):
        if re.fullmatch(r"[;&|()\n]+", word):
            first = True
            continue
        program = Path(word).name
        if first:
            ambiguous = (program in prefixes or word.isdecimal() or word.startswith(("<", ">", "$"))
                         or "=" in word)
        if (first or ambiguous) and program == "git":
            yield index
        first = False


def shell(cwd, command):
    """Recognize direct Git operations only. A PreToolUse hook is no shell sandbox."""
    if not isinstance(command, str) or not command.strip():
        require(not Repository(cwd).mode(), "Missing shell command")
        return
    # Quoting or a line continuation can split the literal tool name.
    if "git" not in command and "git" not in command.translate(str.maketrans("", "", "'\"\\\n")):
        return
    try:
        lexer = shlex.shlex(command.replace("\\\n", ""), posix=True, punctuation_chars=";&|()<>\n")
        lexer.whitespace = " \t\r"
        lexer.whitespace_split = True
        lexer.commenters = ""
        words = list(lexer)
    except ValueError:
        if Repository(cwd).mode():
            raise
        return
    for index in git_positions(words):
        try:
            operation = git_operation(cwd, words[index + 1:])
        except NoProject:
            # A different -C destination does not decide the remaining calls.
            continue
        if not operation:
            continue
        repo, tokens = operation
        # shlex only parses words. It cannot say which options an expansion
        # will supply or whether a substitution mutates the index first.
        literal_free = re.sub(r"'[^']*'", "", command)
        simple = (index == 0 and tokens and not any(re.fullmatch(r"[;&|()<>]+", w) for w in tokens)
                  and not any(sign in literal_free for sign in "\n\r$`*?[{}"))
        require(simple, "Use a separate direct Git command for the prepared index")
        op, args = tokens[0], tokens[1:]
        if op == "commit":
            commit_options(args)
            gates.commit(repo)
        elif op == "merge":
            if args == ["--abort"]:
                return
            flags = [w for w in args if w.startswith("-")]
            require(sorted(flags) == ["--no-commit", "--no-ff"] and len(args) == 3,
                    "Prepare merge with git merge --no-ff --no-commit <branch>, then use git commit")
        elif op == "pull" or op.startswith("-"):
            raise ValueError("Use direct git commit or prepare a merge without committing")


def handle(gate, event):
    cwd = Path(event.get("cwd") or os.getcwd()).resolve(strict=True)
    name = event.get("tool_name")
    data = event.get("tool_input")
    if not isinstance(data, dict):
        require(not Repository(cwd).mode(), "Unrecognized tool input")
        return
    if gate == "commit":
        if name in ("Bash", "exec_command"):
            shell(cwd, data.get("command", data.get("cmd", "")))
        return
    if name in ("Edit", "Write", "NotebookEdit", "apply_patch"):
        repo = Repository(cwd)
        if repo.mode():
            writing(repo, cwd, name, data)


def run(gate):
    try:
        handle(gate, json.load(sys.stdin))
    except NoProject:
        return 0
    except (OSError, ValueError, TypeError, AttributeError, KeyError, subprocess.SubprocessError) as error:
        print("AIOS Coding: " + " ".join(str(error).splitlines())[:1000], file=sys.stderr)
        return 2
    return 0
