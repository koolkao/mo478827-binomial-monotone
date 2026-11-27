#!/bin/sh
# Reproduces every *.out file in this folder (Python 3 with numpy, scipy, mpmath; fixed seeds). Run from this folder.
# None of this is needed for the Lean proof; it is the numerical evidence described in NOTE.md, Section 7.
set -e
python3 prop2.py                  > prop2.out          # Proposition 2: exact values, column tops, sign of f' on a grid
python3 verify.py 1 3000          > verify.out         # identity (1)/(3) exactly; staircase facts; AM-GM sums per step
python3 lemmaC.py full 400        > lemmaC_full.out    # Lemma C: all (k, c, w) with k <= 400
python3 lemmaC.py rand 3000       > lemmaC_rand.out    # Lemma C: random (k, c, w) with k up to 10^8
python3 scan.py 1,2,3,5,10,20,50,100,200,400 1000 1 A > scan_A.out   # 2l <= 1+g: no sign change of f'
python3 scan.py 2,3,5,10,20,50,100,200,400 1000 2 B   > scan_B.out   # 2l > 1+g: f' > 0 somewhere for some (g, l)
echo "all runs finished"
