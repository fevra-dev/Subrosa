# All steps in order, and bands to the 14th harmonic. Results: chain_*.log
I=("nothing done" "--always" "four, all steps" "five, all steps")
/usr/local/bin/python3 real.py 24 > chain_real.log 2>&1
/usr/local/bin/python3 hostile.py 10 > chain_hostile.log 2>&1
for c in "-28 60 10" "-34 60 10" "-28 50.1 10" "-40 60 60" "-40 50.6 60" "-28 50.6 10" "-300 60 60"; do set -- $c; /usr/local/bin/python3 whole.py 10 $1 $2 $3 "${I[@]}"; done > chain_whole.log 2>&1
/usr/local/bin/python3 aware.py 6 pulses -20 > chain_aware.log 2>&1
ENF_SECONDS=600 /usr/local/bin/python3 long.py 3 > chain_long.log 2>&1
