import os

# Gate: one plain-text line, at most 199 characters, no trailing newline.
ENTRY = "Restart required to update: yes, right now, with 40 tabs, 3 half-written replies and one form that took 20 minutes — [Restart and lose it all] [Remind me when I'm braver]"


def main():
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()
