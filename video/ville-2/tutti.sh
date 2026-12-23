#!/bin/bash
# render + finish the remaining reels, one after the other (resumable)
cd "$(dirname "$0")"
declare -A N=([notte]=Diamond_Dark_Blue_villa_di_notte [chalet]=V_Miele_chalet_nella_neve [attico]=Onice_Grigio_attico_sulla_citta [curva]=Onice_Avorio_villa_curva [duo]=Onice_Avorio_e_Grigio_villa_nel_bosco [giardino]=Diamond_Smeraldo_villa_con_giardino)
for s in ${@:-notte chalet giardino}; do
  ./loop.sh $s
  ./finish.sh $s ${N[$s]} > fin_$s.log 2>&1; echo "$s montato $(date +%T)" >> loop.log
done
