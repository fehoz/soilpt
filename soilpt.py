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
