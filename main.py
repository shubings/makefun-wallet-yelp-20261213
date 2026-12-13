#!/usr/bin/env python3
"""Write the entry text deterministically (same output every run)."""
import os

ENTRY = """★☆☆☆☆ 2 a.m. impulse buys, three subscriptions never opened, and he still checks me like the balance changed. Would not be carried again."""

def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    try:
        os.makedirs(out_dir, exist_ok=True)
    except OSError:
        out_dir = "."
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY.rstrip("\n") + "\n")

if __name__ == "__main__":
    main()
