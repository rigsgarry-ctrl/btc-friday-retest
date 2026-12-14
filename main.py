from pathlib import Path


CALL = (
    "BTC $45,646 at the UTC close on Friday, Dec 18. "
    "US spot Bitcoin ETFs shed $197.2M on Dec 11. I expect weaker demand to pull BTC back to that day's low."
)


def write_entry(directory: Path) -> None:
    (directory / "entry.txt").write_text(CALL, encoding="utf-8")


if __name__ == "__main__":
    write_entry(Path("/output"))
