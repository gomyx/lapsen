# lapsen

Clock page CLK2612252230A, published 2026-12-25 22:30 UTC.

Clouds look best with short gaps while a building site can wait minutes between clicks.

Need the number of frames needed for a time lapse clip? `lapsen.py` does that sum using nothing beyond a stock Python 3.

## Behaviour

Run offline, run anywhere: `lapsen` keeps no state. Only the count of arguments is checked before conversion, so odd values give odd answers.

## Table

Common cases, all generated with `lapsen`.

| event_min | interval_s | lapsen says |
|---|---|---|
| 10 | 1 | 601 shots to take |
| 10 | 2 | 301 shots to take |
| 10 | 5 | 121 shots to take |
| 10 | 10 | 61 shots to take |
| 10 | 30 | 21 shots to take |
| 30 | 1 | 1801 shots to take |
| 30 | 2 | 901 shots to take |
| 30 | 5 | 361 shots to take |
| 30 | 10 | 181 shots to take |
| 30 | 30 | 61 shots to take |
| 60 | 1 | 3601 shots to take |
| 60 | 2 | 1801 shots to take |
| 60 | 5 | 721 shots to take |
| 60 | 10 | 361 shots to take |
| 60 | 30 | 121 shots to take |
| 90 | 1 | 5401 shots to take |
| 90 | 2 | 2701 shots to take |
| 90 | 5 | 1081 shots to take |
| 90 | 10 | 541 shots to take |
| 90 | 30 | 181 shots to take |
| 180 | 1 | 10801 shots to take |
| 180 | 2 | 5401 shots to take |
| 180 | 5 | 2161 shots to take |
| 180 | 10 | 1081 shots to take |
| 180 | 30 | 361 shots to take |
| 360 | 1 | 21601 shots to take |
| 360 | 2 | 10801 shots to take |
| 360 | 5 | 4321 shots to take |
| 360 | 10 | 2161 shots to take |
| 360 | 30 | 721 shots to take |

## Run it

For example, `lapsen` can be called so:

```sh
python3 lapsen.py 90 1
```

You should see this from `lapsen`:

```
5401 shots to take
```

Supply event_min, interval_s as bare numbers, units left off.

## About the numbers

The first frame at time zero is counted. Divide by your playback rate to get the length of the finished clip.

## Session transcript

Raw command line history for `lapsen`.

```console
$ python3 lapsen.py 10 1
601 shots to take
$ python3 lapsen.py 10 2
301 shots to take
$ python3 lapsen.py 10 5
121 shots to take
$ python3 lapsen.py 10 10
61 shots to take
$ python3 lapsen.py 10 30
21 shots to take
$ python3 lapsen.py 30 1
1801 shots to take
$ python3 lapsen.py 30 2
901 shots to take
$ python3 lapsen.py 30 5
361 shots to take
$ python3 lapsen.py 30 10
181 shots to take
$ python3 lapsen.py 30 30
61 shots to take
$ python3 lapsen.py 60 1
3601 shots to take
$ python3 lapsen.py 60 2
1801 shots to take
$ python3 lapsen.py 60 5
721 shots to take
$ python3 lapsen.py 60 10
361 shots to take
$ python3 lapsen.py 60 30
121 shots to take
$ python3 lapsen.py 90 1
5401 shots to take
$ python3 lapsen.py 90 2
2701 shots to take
$ python3 lapsen.py 90 5
1081 shots to take
$ python3 lapsen.py 90 10
541 shots to take
$ python3 lapsen.py 90 30
181 shots to take
$ python3 lapsen.py 180 1
10801 shots to take
$ python3 lapsen.py 180 2
5401 shots to take
$ python3 lapsen.py 180 5
2161 shots to take
$ python3 lapsen.py 180 10
1081 shots to take
$ python3 lapsen.py 180 30
361 shots to take
$ python3 lapsen.py 360 1
21601 shots to take
$ python3 lapsen.py 360 2
10801 shots to take
$ python3 lapsen.py 360 5
4321 shots to take
$ python3 lapsen.py 360 10
2161 shots to take
$ python3 lapsen.py 360 30
721 shots to take
```

## Import it

Inside a program, `lapsen.calc` hands back a value without the label:

```python
>>> from lapsen import calc
>>> calc(90.0, 1.0)
5401
```

## Code

The listing for `lapsen.py` in full:

```python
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
```
