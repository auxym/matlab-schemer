#! /usr/bin/env python

"""
convert_prf_to_hex.py

Convert color codes in Matlab .prf preferences file from RGB signed
integer to hex code.

Usage:

python convert_prf_to_hex.py file.prf

Output is written to stdout.
"""

import re

import sys

import struct

pat_color = re.compile(r"^([^#]+=\s*C)(0[xX][a-fA-F0-9]+|[+-]?\d+)([ ]*)(.*)")

with open(sys.argv[1], "rt") as f:
    input_lines = f.readlines()

for line in input_lines:
    m = pat_color.match(line)
    if not m:
        sys.stdout.write(line)
        continue

    color_str = m.group(2)
    if color_str.lower().startswith("0x"):
        sys.stdout.write(line)
        continue

    color_bytes = struct.pack(">l", int(color_str))
    hexcode = "0x{:02X}{:02X}{:02X}".format(*color_bytes[1:])

    padding_old = m.group(3)
    comment = m.group(4)
    padding = " " * (len(padding_old) + len(color_str) - len(hexcode))

    sys.stdout.write(m.group(1) + hexcode + padding + comment + "\n")
    
