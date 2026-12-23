#!/usr/bin/env python3
"""Three questions, then a 5-minute timer.

    python focus.py
    python focus.py --minutes 10

Whatever you type under "not now" is saved to parked.md, so your head can let go.
Standard library only.
"""
import argparse
import datetime as dt
import pathlib
import time

PARKED = pathlib.Path(__file__).with_name("parked.md")


def ask_list(prompt):
    print(prompt)
    items = []
    while line := input("  - ").strip():
        items.append(line)
    return items


def park(items, now=None):
    if items:
        with PARKED.open("a", encoding="utf-8") as f:
            f.write(f"\n## {now or dt.datetime.now():%Y-%m-%d %H:%M}\n\n")
            f.writelines(f"- [ ] {item}\n" for item in items)


def run_timer(seconds):
    end = time.monotonic() + seconds
    while (left := end - time.monotonic()) > 0:
        done = int(20 * (1 - left / seconds))
        print(f"\r  [{'#' * done}{'.' * (20 - done)}] {int(left // 60)}:{int(left % 60):02d} ", end="", flush=True)
        time.sleep(min(0.5, left))
    print(f"\r  [{'#' * 20}] 0:00 \a")


def main():
    p = argparse.ArgumentParser(description="Three questions, then a short focus timer.")
    p.add_argument("--minutes", type=float, default=5)
    a = p.parse_args()
    if a.minutes <= 0:
        p.error("--minutes must be more than 0")
    try:
        step = input('Next physical step (like "open the file"): ').strip() or "the next step"
        input("Which distraction keeps winning? Move it away, then press Enter: ")
        park(ask_list("Not now, but not forgotten (empty line to finish):"))
        print(f"\nOnly this: {step}")
        run_timer(a.minutes * 60)
        print("Time. You are allowed to stop. Or press the up arrow and go again.")
    except (KeyboardInterrupt, EOFError):
        print("\nStopped. Starting was the hard part.")


if __name__ == "__main__":
    main()
