"""Illustrate scoped task assignment with a simulated clock and local fixtures."""

from dataclasses import dataclass


@dataclass(frozen=True)
class Lease:
    workspace: str
    task: str
    expires: int


def recall(lease: Lease, workspace: str, task: str, now: int, notes: dict) -> str:
    if now >= lease.expires:
        return "Expired lease. Request a new assignment."
    if (workspace, task) != (lease.workspace, lease.task):
        return "Outside assignment. No notes returned."
    return notes.get((workspace, task), "No notes for this task.")


if __name__ == "__main__":
    lease = Lease("Studio", "proof", expires=12)
    notebook = {("Studio", "proof"): "Use the blue swatch."}
    print("Lease        Studio / proof, valid until tick 12")
    for tick, space in [(9, "Studio"), (10, "Gallery"), (12, "Studio")]:
        result = recall(lease, space, "proof", tick, notebook)
        print(f"{tick:02} {space:<9} {result}")
