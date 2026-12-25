cd /f/stake/docs/research/physical-comedy/sims
for g in "$@"; do timeout 300 python -X utf8 acts.py $g 1000000 200000 > ../cache/sim_$g.log 2>&1; echo end >> ../cache/sim_$g.log; done
