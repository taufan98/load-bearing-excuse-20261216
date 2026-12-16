import os

ENTRY = (
    "My temporary race fix was sleep(0.3); three services now schedule "
    "around that pause, so removing it wakes them all at once to "
    "stampede the database and take production down."
)


def main():
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
