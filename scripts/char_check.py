#!/usr/bin/env python3
"""Check ad copy lengths. One item per line in a text file, prefixed by field:
  h: headline text      (Google RSA headline, 30)
  d: description text   (Google RSA description, 90)
  p: path               (Google path, 15)
  mt: meta primary text (125 visible)
  mh: meta headline     (40 visible)
  li: linkedin intro    (150 visible)
  x: x post             (280)
python3 char_check.py copy.txt
"""
import sys
LIM = {"h": 30, "d": 90, "p": 15, "mt": 125, "mh": 40, "li": 150, "x": 280}
bad = 0
for line in open(sys.argv[1], encoding="utf-8"):
    line = line.rstrip("\n")
    if ":" not in line: continue
    k, t = line.split(":", 1); k = k.strip().lower(); t = t.strip()
    if k not in LIM: continue
    n = len(t); ok = n <= LIM[k]; bad += not ok
    print(f"{'OK ' if ok else 'OVER'} {k:>2} {n:>3}/{LIM[k]}  {t}")
sys.exit(1 if bad else 0)
