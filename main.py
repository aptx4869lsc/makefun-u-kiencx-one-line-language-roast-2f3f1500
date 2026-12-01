#!/usr/bin/env python3
import os

LINE = "Python: the language where 'it works on my machine' is a supported deployment target."


def main():
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
# rev 14
