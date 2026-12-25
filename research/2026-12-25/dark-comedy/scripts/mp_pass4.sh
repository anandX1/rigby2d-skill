#!/bin/bash
# one demo at a time; for the Twist games also opens menu -> info so the paytable pages load. Skips what is already on disk (.menu / .info marker).
cd "$(dirname "$0")"; D=../cache/maths
W='sbutton.close-button;w1;155,639;w1;155,453;w3;m640,380;d;h;r350;r350;r350;r350;r350;r350;r350;r350;r350;r350;r350;r350;r350;r350'
run(){ n=${1/\//__}; [ -f $D/demo/$n/.$4 ] && return; rm -f $D/demo/$n/c*.png $D/demo/$n/dom*.txt $D/demo/$n/text*.txt; SPINS=$3 timeout 290 python -X utf8 mp_capture.py $1 240 "$2" >> $D/cap.log 2>/dev/null || echo "$n stopped" >> $D/cap.log
 [ $(ls $D/demo/$n/js 2>/dev/null | wc -l) -ge 5 ] && touch $D/demo/$n/.$4; sleep 2; }
for pass in 1 2; do
run twist/48-bank-basher-2 "$W" 0 info
run twist/40-tongue-game "$W" 0 info
run paperclip/midas-squares "d" 14 menu
run paperclip/toon-biker "d" 14 menu
run twist/46-clock "$W" 10 info
run twist/58-samurai-dogs-2 "$W" 10 info
run donut-gaming/rack-city-baddies "h;d" 14 menu
run valkyrie/odins-vault "h;d" 14 menu
run evoslot/pumpoween "d" 10 menu
run coreffect-interactive/bouncy-skelly "h;d" 10 menu
run valkyrie/tiki-wiki-wild "h;d" 10 menu
run donut-gaming/cattle-clash "h;d" 10 menu
run donut-gaming/gates-of-love "h;d" 10 menu
run donut-gaming/ganja-snail "h;d" 10 menu
run mirror-image-gaming/drop-the-boss "h;d" 6 menu
done
echo PASS4DONE >> $D/cap.log
