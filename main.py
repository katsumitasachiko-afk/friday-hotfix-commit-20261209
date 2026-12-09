"""Write the fixed hotfix subject to the competition artifact."""

from pathlib import Path


SOURCE_PATH = Path(__file__).resolve().with_name("sentence.txt")
OUTPUT_PATH = Path("/output/entry.txt")


def main() -> None:
    # Preserve the source exactly and reject line terminators instead of stripping them.
    entry = SOURCE_PATH.read_bytes().decode("utf-8")
    if not entry.strip() or not 1 <= len(entry) <= 100:
        raise ValueError("The commit subject must contain 1 to 100 characters.")
    if entry.splitlines() != [entry]:
        raise ValueError("The commit subject must occupy one line without a terminator.")
    if not entry.isascii():
        raise ValueError("The commit subject must contain only ASCII characters.")

    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_bytes(entry.encode("utf-8"))
    # The grader reads the artifact as a different user, regardless of the umask.
    OUTPUT_PATH.chmod(0o644)


if __name__ == "__main__":
    main()
