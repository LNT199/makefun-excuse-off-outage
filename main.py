import os

EXCUSE = (
    "At 12:08 the database hit 412 deadlocks, so I set MySQL max_connections to 1; "
    "$390,000 in checkouts failed while Finance's CSV export held the single slot. "
    "Deadlocks are zero."
)


def main():
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(EXCUSE + "\n")
    print(EXCUSE)


if __name__ == "__main__":
    main()
