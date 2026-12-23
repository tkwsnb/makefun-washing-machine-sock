from pathlib import Path

CONFESSION = "I ate the striped sock on purpose:"
DEMAND = (
    "you keep stuffing me past the load line, so I took one hostage "
    "until the bleach stops and the delicates get their own cycle."
)
ENTRY_TEXT = " ".join((CONFESSION, DEMAND))


def main() -> None:
    output_path = Path("/output/entry.txt")
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_bytes(ENTRY_TEXT.encode("utf-8"))


if __name__ == "__main__":
    main()
