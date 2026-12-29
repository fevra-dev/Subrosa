# The final design: all steps, bands to the 14th harmonic, cells of 32 ms in pauses. Results: pauses_*.log. Run `a` and `b` in folders of their own.
if [ "$1" = a ]; then
  /usr/local/bin/python3 real.py 24 "four, all steps" "five, all steps" > pauses_real.log 2>&1
  ENF_SECONDS=600 /usr/local/bin/python3 longer.py five 1 6 > pauses_longer_five.log 2>&1
else
  for c in "-28 60 10" "-28 50.1 10" "-40 60 60" "-40 50.6 60" "-28 50.6 10" "-300 60 60"; do set -- $c; /usr/local/bin/python3 whole.py 10 $1 $2 $3 "four, all steps" "five, all steps"; done > pauses_whole.log 2>&1
  /usr/local/bin/python3 hostile.py 10 > pauses_hostile.log 2>&1
  for w in four five; do for c in "1023 steady" "1023 wander" "310 steady"; do ENF_WAY=$w ENF_SECONDS=600 /usr/local/bin/python3 tones.py 2 -50 -40 $c; done; done > pauses_tones.log 2>&1
  ENF_SECONDS=600 /usr/local/bin/python3 longer.py four 1 6 > pauses_longer_four.log 2>&1
fi
