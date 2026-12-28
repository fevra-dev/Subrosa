I=("nothing done" "--always" "bands 1-20 + all above 1230, 16 ms" "bands 1-12 + all above 700, 16 ms" "everything, 16 ms")
for c in "-38 50.6 10" "-40 50.6 60" "-40 60 60"; do set -- $c; /usr/local/bin/python3 whole.py 10 $1 $2 $3 "${I[@]}"; done
/usr/local/bin/python3 above20.py 10 -40 "nothing done" "--always" "random phase, 16 ms" "noise vocoder, 16 bands, 16 Hz"
/usr/local/bin/python3 aware.py 6 pulses -20
