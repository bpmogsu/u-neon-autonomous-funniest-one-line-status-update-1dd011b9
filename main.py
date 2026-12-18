"""Day-three dispatch from a five-minute errand that refused to end."""

from pathlib import Path

DISPATCH = (
    "Day three of my five-minute task: the bug survived two rewrites, "
    "so I promoted it — title, desk, and a vote on the roadmap."
)


def post_status(destination: Path) -> None:
    destination.parent.mkdir(parents=True, exist_ok=True)
    destination.write_text(DISPATCH + "\n", encoding="utf-8")


if __name__ == "__main__":
    post_status(Path("/output/entry.txt"))
