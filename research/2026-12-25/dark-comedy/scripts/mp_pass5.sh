#!/bin/bash
# clean games first (order of 25 December 2026, 03:40). One demo at a time.
cd "$(dirname "$0")"; D=../cache/maths
run(){ n=${1/\//__}; [ -f $D/demo/$n/.menu ] && return; SPINS=$3 timeout 290 python -X utf8 mp_capture.py $1 200 "$2" >> $D/cap.log 2>/dev/null || echo "$n stopped" >> $D/cap.log
 [ $(du -sk $D/demo/$n/js 2>/dev/null | cut -f1) -ge 100 ] && touch $D/demo/$n/.menu; sleep 2; }
for pass in 1 2; do
for g in vandal/hard-hat-havoc coreffect-interactive/angry-balls terminal-games/motherclucker black-coffee-studios/grease-monkey black-coffee-studios/the-deep daedalus/dead-canyon terminal-games/immortal; do run $g "h;d" 25; done
done
echo PASS5DONE >> $D/cap.log
