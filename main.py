"""Monday Ate My Alarm - one-line excuse entry."""
import os

LINE = "Sorry I'm late—I attended your 6:40 a.m. dream meeting, you snoozed my alarm three times, and HR still hasn't released the minutes."


def validate(line):
    assert "\n" not in line, "one line only"
    assert len(line) <= 160, f"too long: {len(line)}"
    return line


def main():
    line = validate(LINE)
    out_dir = "/output" if os.path.isdir("/output") else "."
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(line + "\n")
    print(line)


if __name__ == "__main__":
    main()
