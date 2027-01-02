#!/bin/bash
cd "$(dirname "$0")"
for k in 1 2 3 4 5 6; do W=720 SPP=7 TH=.08 FR=0,341,1 python3 render.py >> rend.log 2>&1; [ $(ls fr/????.png | wc -l) -ge 341 ] && break; done
touch done
