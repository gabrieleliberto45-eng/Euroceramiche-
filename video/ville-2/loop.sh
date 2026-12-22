#!/bin/bash
# renders the four scenes in turn; resumable, two workers per scene (even / odd frames)
cd "$(dirname "$0")"
for s in ${@:-mare notte chalet giardino}; do
  for try in 1 2 3 4 5; do
    [ $(ls fr_$s 2>/dev/null | grep -cE '^[0-9]{4}\.png$') -ge 351 ] && break
    for o in 0 1; do W=864 SPP=5 TH=.08 STEP=2 OFF=$o THR=2 nice -n 12 python3 render.py $s >> log_$s$o.txt 2>&1 & done; wait
  done
  echo "$s done $(date +%T)" >> loop.log
done
