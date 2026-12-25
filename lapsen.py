#!/usr/bin/env python3
"""lapsen: number of frames needed for a time lapse clip."""
import sys


def calc(event_min, interval_s):
    """lapsen takes event_min, interval_s."""
    return int(event_min*60//interval_s)+1


if __name__ == "__main__":
    if len(sys.argv) != 3:
        sys.exit("usage: lapsen.py event_min interval_s")
    lapsen_in = [float(x) for x in sys.argv[1:]]
    print(calc(*lapsen_in), "shots to take")
