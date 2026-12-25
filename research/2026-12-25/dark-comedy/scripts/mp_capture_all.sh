#!/bin/bash
# one demo at a time; finished games are skipped
cd "$(dirname "$0")"; D=../cache/maths
for g in twist/40-tongue-game twist/48-bank-basher-2 paperclip/lazy-vampire paperclip/midas-squares evoslot/haunted_duels coreffect-interactive/candy-swipe valkyrie/odins-vault donut-gaming/ganja-snail donut-gaming/rack-city-baddies twist/46-clock twist/58-samurai-dogs-2 paperclip/toon-biker paperclip/zephyrs-blessing evoslot/pumpoween coreffect-interactive/bouncy-skelly valkyrie/tiki-wiki-wild donut-gaming/cattle-clash mirror-image-gaming/drop-the-boss; do
  n=${g/\//__}; grep -q "^$n files" $D/cap.log && continue
  timeout 170 python -X utf8 mp_capture.py $g 120 >> $D/cap.log 2>/dev/null || echo "$n timeout" >> $D/cap.log
  sleep 2
done
echo ALLDONE >> $D/cap.log
