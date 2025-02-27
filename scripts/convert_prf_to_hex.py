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

pat_color = re.compile(r"^([^#]+=\s*C)([+-]?\d+)")

fh = open(sys.argv[1], "rt")
for line in fh.readlines():
    m = pat_color.match(line)
    if not m:
        sys.stdout.write(line)
        continue

    color_str = m.group(2)
    color_bytes = struct.pack(">l", int(color_str))
    hexcode = "0x{:02x}{:02x}{:02x}".format(*color_bytes[1:])
    padding = " " * (len(color_str) - len(hexcode))

    sys.stdout.write(pat_color.sub(f'\\g<1>{hexcode}{padding}', line, 1))
fh.close()
    
