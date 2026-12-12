"""First-parent state transitions. This line deliberately does not follow the plan base."""
from dataclasses import dataclass

import history
from paths import PLAN, changed_code, require


def project_plan(view):
    return view.plan if view.marked else None


def status(view, ident):
    parsed = project_plan(view)
    step = parsed and parsed.steps.get(ident)
    return step.status if step else ""


def completed(before, after):
    return [step for key, step in after.steps.items()
            if step.status == "done" and
            (not before or key not in before.steps or before.steps[key].status != "done")]


def prior_completion(repo, ref, ident):
    """Only changes to the first parent's plan can introduce a new completion."""
    if not ref:
        return ""
    revisions = repo.git("rev-list", "--first-parent", ref, "--", PLAN).decode().splitlines()
    for oid in revisions:
        if status(repo.view(oid), ident) == "done":
            return oid
    return ""


@dataclass(frozen=True)
class Cycle:
    reopen: str = ""
    anchor: str = ""
    problem: str = ""

    def check(self):
        require(not self.problem, self.problem)
        return self


def cycle(repo, step, *, finishing=False):
    """Find the preceding boundary and earliest assigned code in the active run.

    For a completed step the report needs its last completed run, even if later
    commits changed other steps. The commit gate always starts from HEAD.
    """
    ident = step.id
    cursor = repo.head
    if finishing and step.status == "done":
        while cursor and status(repo.view(cursor), ident) == "done":
            cursor = repo.first(cursor)
    anchor = ""
    first_active = ""
    while cursor:
        this = repo.view(cursor)
        if status(this, ident) != "in progress":
            break
        parents = repo.parents(cursor)
        before = repo.view(repo.first(cursor))
        if len(parents) < 2:
            assigned = history.assigned(project_plan(before), this.plan)
            if (assigned and assigned.id == ident and
                    changed_code(before, this, before.layout, this.layout)):
                anchor = cursor
        first_active = cursor
        cursor = before.ref
    if cursor and status(repo.view(cursor), ident) == "done":
        if not first_active:
            return Cycle(problem="Uncommitted reopen: " + ident)
        start = repo.view(first_active)
        previous = repo.view(cursor)
        if len(repo.parents(first_active)) > 1 or changed_code(previous, start, previous.layout, start.layout):
            return Cycle(problem="Invalid reopen commit: " + ident)
        return Cycle(first_active, anchor)
    if prior_completion(repo, cursor, ident):
        return Cycle(problem="Restore done before reopening " + ident)
    return Cycle(anchor=anchor)


def completion_rank(repo, parsed):
    """Newest first. Plan order breaks a tie in favor of the bottom row."""
    pending = {key for key, step in parsed.steps.items() if step.status == "done"}
    order = {}
    view = repo.last
    for ident in list(pending):
        if status(view, ident) != "done":
            order[ident] = 0
            pending.remove(ident)
    distance = 1
    while pending and view.ref:
        previous = repo.view(repo.first(view.ref))
        for ident in list(pending):
            if status(previous, ident) != "done":
                order[ident] = distance
                pending.remove(ident)
        view = previous
        distance += 1
    return order
