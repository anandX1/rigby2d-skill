#!/bin/bash
# last two clean games: Immortal and The Deep (its real id is the-kraken). One demo at a time.
cd "$(dirname "$0")"; D=../cache/maths
for pass in 1 2; do for g in terminal-games/immortal black-coffee-studios/the-kraken; do n=${g/\//__}
 [ $(du -sk $D/demo/$n/js 2>/dev/null | cut -f1 || echo 0) -ge 100 ] && continue
 SPINS=10 timeout 290 python -X utf8 mp_capture.py $g 230 "h;d" >> $D/cap.log 2>/dev/null || echo "$n stopped" >> $D/cap.log; sleep 2; done; done
echo PASS6DONE >> $D/cap.log
