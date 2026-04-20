#!/usr/bin/env python3
"""CLI Pomodoro Timer."""

import argparse
import sys
import time
from datetime import datetime


def format_time(seconds: int) -> str:
    minutes, sec = divmod(seconds, 60)
    return f"{minutes:02d}:{sec:02d}"


def countdown(label: str, duration_seconds: int) -> None:
    end_time = time.time() + duration_seconds
    print(f"\n{label} started at {datetime.now().strftime('%H:%M:%S')} "
          f"({duration_seconds // 60} min)")
    try:
        while True:
            remaining = int(end_time - time.time())
            if remaining <= 0:
                break
            bar = progress_bar(duration_seconds - remaining, duration_seconds)
            sys.stdout.write(f"\r{label}: {format_time(remaining)} {bar}")
            sys.stdout.flush()
            time.sleep(1)
    except KeyboardInterrupt:
        print("\nInterrupted.")
        sys.exit(0)
    sys.stdout.write(f"\r{label}: 00:00 {progress_bar(1, 1)}\n")
    bell()
    print(f"{label} complete!")


def progress_bar(done: int, total: int, width: int = 30) -> str:
    filled = int(width * done / total) if total else width
    return "[" + "#" * filled + "-" * (width - filled) + "]"


def bell() -> None:
    sys.stdout.write("\a")
    sys.stdout.flush()


def run(work: int, short_break: int, long_break: int, cycles: int) -> None:
    for cycle in range(1, cycles + 1):
        print(f"\n=== Cycle {cycle} / {cycles} ===")
        countdown("Work", work * 60)
        if cycle == cycles:
            break
        if cycle % 4 == 0:
            countdown("Long break", long_break * 60)
        else:
            countdown("Short break", short_break * 60)
    print("\nAll cycles complete. Nice work.")


def main() -> None:
    parser = argparse.ArgumentParser(description="CLI Pomodoro Timer")
    parser.add_argument("-w", "--work", type=int, default=25,
                        help="Work minutes (default 25)")
    parser.add_argument("-s", "--short", type=int, default=5,
                        help="Short break minutes (default 5)")
    parser.add_argument("-l", "--long", type=int, default=15,
                        help="Long break minutes (default 15)")
    parser.add_argument("-c", "--cycles", type=int, default=4,
                        help="Number of work cycles (default 4)")
    args = parser.parse_args()
    run(args.work, args.short, args.long, args.cycles)


if __name__ == "__main__":
    main()
