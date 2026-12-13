"""Write the one line to the boss that would never be sent."""

import os

ENTRY = (
    "You read our 'anonymous' survey aloud and guessed who wrote "
    "each answer, then wondered why every comment this quarter "
    "just says 'all good.'"
)


def main() -> None:
    input_dir = os.environ.get("MAKEFUN_INPUT_DIR") or "/input"
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    _ = input_dir
    line = ENTRY.strip()
    if not 1 <= len(line) <= 200:
        raise ValueError("entry must be 1 to 200 characters")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as handle:
        handle.write(line + "\n")


if __name__ == "__main__":
    main()
