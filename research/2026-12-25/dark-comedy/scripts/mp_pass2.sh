#!/bin/bash
# waits for the first pass, then repeats games whose scripts did not arrive (needs 5 files and 150 KB). One demo at a time.
cd "$(dirname "$0")"; D=../cache/maths
until grep -q ALLDONE $D/cap.log; do sleep 5; done
for pass in 1 2 3; do for g in twist/48-bank-basher-2 twist/40-tongue-game paperclip/midas-squares evoslot/haunted_duels coreffect-interactive/candy-swipe donut-gaming/ganja-snail donut-gaming/rack-city-baddies valkyrie/odins-vault paperclip/toon-biker paperclip/zephyrs-blessing evoslot/pumpoween twist/46-clock twist/58-samurai-dogs-2 donut-gaming/cattle-clash coreffect-interactive/bouncy-skelly valkyrie/tiki-wiki-wild donut-gaming/gates-of-love mirror-image-gaming/drop-the-boss paperclip/lazy-vampire; do
  n=${g/\//__}; r=$(grep -c '"play"' $D/demo/$n/rounds.jsonl 2>/dev/null || true); k=$(du -sk $D/demo/$n/js 2>/dev/null | cut -f1)
  case $g in twist/*) need=100;; *) need=150;; esac
  [ "${k:-0}" -ge $need ] && [ "${r:-0}" -ge 3 ] && continue
  timeout 240 python -X utf8 mp_capture.py $g 190 >> $D/cap.log 2>/dev/null || true
  sleep 2
done; done
echo PASS2DONE >> $D/cap.log
