#!/bin/bash
# one demo at a time; also opens the in-game menu so the paytable pages load. Skips what is already on disk. usage: mp_pass3.sh
cd "$(dirname "$0")"; D=../cache/maths
W='sbutton.close-button;w1;155,639;w1;h;simg[src*=paytable];w3;h;d;m640,380;r450;r450;r450;r450;r450;r450;r450;r450;r450'
run(){ n=${1/\//__}; [ -f $D/demo/$n/.menu ] && return; SPINS=$3 timeout 290 python -X utf8 mp_capture.py $1 240 "$2" >> $D/cap.log 2>/dev/null || echo "$n stopped" >> $D/cap.log
 [ $(ls $D/demo/$n/js 2>/dev/null | wc -l) -ge 5 ] && touch $D/demo/$n/.menu; sleep 2; }
for pass in 1 2; do
run twist/40-tongue-game "$W" 0
run twist/48-bank-basher-2 "$W" 0
run paperclip/midas-squares "d" 14
run paperclip/toon-biker "d" 14
run donut-gaming/rack-city-baddies "h;d" 14
run valkyrie/odins-vault "h;d" 14
run twist/46-clock "$W" 10
run twist/58-samurai-dogs-2 "$W" 10
run evoslot/pumpoween "d" 10
run coreffect-interactive/bouncy-skelly "h;d" 10
run valkyrie/tiki-wiki-wild "h;d" 10
run donut-gaming/cattle-clash "h;d" 10
run donut-gaming/gates-of-love "h;d" 10
run donut-gaming/ganja-snail "h;d" 10
run mirror-image-gaming/drop-the-boss "h;d" 6
done
echo PASS3DONE >> $D/cap.log
