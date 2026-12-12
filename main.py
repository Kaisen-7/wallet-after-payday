"""Your Wallet the Day After Payday: one honest line."""

import os

LINE = (
    "Yesterday I held a whole salary; today it's an $86 shoe receipt, the "
    "$19 subscription I swore I'd cancelled, and my cousin's wedding "
    "envelope, and three coins having a meeting. Payday was a layover."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
