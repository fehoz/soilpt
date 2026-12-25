# soilpt

Clock page CLK2612250000A, published 2026-12-25 00:00 UTC.

soilpt is one small Python file that works out the litres of potting soil for round pots. It needs Python 3 and nothing else.

## Behaviour

The script takes positional arguments only and prints a single line. It reads no files, opens no network connection and writes nothing to disk. With the wrong number of arguments it prints a usage line and exits with an error, and text that is not a number stops it with a Python ValueError.

## Code

```python
#!/usr/bin/env python3
"""soilpt: litres of potting soil for round pots."""
import sys
from math import ceil


def calc(a, b, c):
    """Arguments: diameter_cm, height_cm, pots."""
    return round(3.141592653589793*(a/2)**2*b*c/1000,1)


if __name__ == "__main__":
    if len(sys.argv) != 4:
        sys.exit("usage: soilpt.py diameter_cm height_cm pots")
    values = [float(x) for x in sys.argv[1:]]
    print(calc(*values), "litres")
```
## Assumptions

Pots usually taper, so the true volume is a little lower than a cylinder. Leave a finger of space below the rim for watering.

## Sample calls

The same calls as typed in a terminal:

```console
$ python3 soilpt.py 10 10 3
2.4 litres
$ python3 soilpt.py 10 15 3
3.5 litres
$ python3 soilpt.py 10 20 3
4.7 litres
$ python3 soilpt.py 10 30 3
7.1 litres
$ python3 soilpt.py 10 40 3
9.4 litres
$ python3 soilpt.py 14 10 3
4.6 litres
$ python3 soilpt.py 14 15 3
6.9 litres
$ python3 soilpt.py 14 20 3
9.2 litres
$ python3 soilpt.py 14 30 3
13.9 litres
$ python3 soilpt.py 14 40 3
18.5 litres
$ python3 soilpt.py 20 10 3
9.4 litres
$ python3 soilpt.py 20 15 3
14.1 litres
$ python3 soilpt.py 20 20 3
18.8 litres
$ python3 soilpt.py 20 30 3
28.3 litres
$ python3 soilpt.py 20 40 3
37.7 litres
$ python3 soilpt.py 25 10 3
14.7 litres
$ python3 soilpt.py 25 15 3
22.1 litres
$ python3 soilpt.py 25 20 3
29.5 litres
$ python3 soilpt.py 25 30 3
44.2 litres
$ python3 soilpt.py 25 40 3
58.9 litres
$ python3 soilpt.py 30 10 3
21.2 litres
$ python3 soilpt.py 30 15 3
31.8 litres
$ python3 soilpt.py 30 20 3
42.4 litres
$ python3 soilpt.py 30 30 3
63.6 litres
$ python3 soilpt.py 30 40 3
84.8 litres
$ python3 soilpt.py 40 10 3
37.7 litres
$ python3 soilpt.py 40 15 3
56.5 litres
$ python3 soilpt.py 40 20 3
75.4 litres
$ python3 soilpt.py 40 30 3
113.1 litres
$ python3 soilpt.py 40 40 3
150.8 litres
```

## Run it

```sh
python3 soilpt.py 20 20 3
```

Output:

```
18.8 litres
```

The arguments, in order, are diameter_cm, height_cm, pots. All of them are plain numbers.

## Worked values

Every row below was printed by the script itself, with pots fixed at 3.

| diameter_cm | height_cm | result |
|---|---|---|
| 10 | 10 | 2.4 litres |
| 10 | 15 | 3.5 litres |
| 10 | 20 | 4.7 litres |
| 10 | 30 | 7.1 litres |
| 10 | 40 | 9.4 litres |
| 14 | 10 | 4.6 litres |
| 14 | 15 | 6.9 litres |
| 14 | 20 | 9.2 litres |
| 14 | 30 | 13.9 litres |
| 14 | 40 | 18.5 litres |
| 20 | 10 | 9.4 litres |
| 20 | 15 | 14.1 litres |
| 20 | 20 | 18.8 litres |
| 20 | 30 | 28.3 litres |
| 20 | 40 | 37.7 litres |
| 25 | 10 | 14.7 litres |
| 25 | 15 | 22.1 litres |
| 25 | 20 | 29.5 litres |
| 25 | 30 | 44.2 litres |
| 25 | 40 | 58.9 litres |
| 30 | 10 | 21.2 litres |
| 30 | 15 | 31.8 litres |
| 30 | 20 | 42.4 litres |
| 30 | 30 | 63.6 litres |
| 30 | 40 | 84.8 litres |
| 40 | 10 | 37.7 litres |
| 40 | 15 | 56.5 litres |
| 40 | 20 | 75.4 litres |
| 40 | 30 | 113.1 litres |
| 40 | 40 | 150.8 litres |

## Import it

```python
>>> from soilpt import calc
>>> calc(20, 20, 3)
'18.8'
```

