import os

LINE = (
    "I missed it because I spent the last hour perfecting this apology "
    "— three drafts, and the subject line alone took forty minutes."
)


def write_entry() -> str:
    if not 1 <= len(LINE) <= 140:
        raise ValueError("line outside the 1-140 character gate")
    folder = "/output" if os.access("/output", os.W_OK) else "output"
    os.makedirs(folder, exist_ok=True)
    target = os.path.join(folder, "entry.txt")
    with open(target, "w", encoding="utf-8") as handle:
        handle.write(LINE)
    os.chmod(target, 0o644)
    return target


if __name__ == "__main__":
    write_entry()
