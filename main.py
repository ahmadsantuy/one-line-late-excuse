import os

LINE = (
    "LateLine writes a boss-ready late excuse in 3 seconds: "
    "40 lines, delay slider, one-tap Slack send. "
    "'I snoozed 7 alarms and waved at my bus.' Download free."
)


def main() -> None:
    assert len((LINE + "\n").encode("utf-8")) <= 160
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "wb") as handle:
        handle.write((LINE + "\n").encode("utf-8"))
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
