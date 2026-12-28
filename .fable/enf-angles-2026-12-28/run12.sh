# The final versions. Results: final.log
I=("nothing done" "--always" four five)
for c in "-28 60 10" "-34 60 10" "-28 50.1 10" "-40 60 60" "-40 50.6 60" "-28 50.6 10"; do set -- $c; /usr/local/bin/python3 whole.py 10 $1 $2 $3 "${I[@]}"; done
/usr/local/bin/python3 whole.py 20 -300 60 60 "nothing done" four five
/usr/local/bin/python3 aware.py 6 pulses -20
/usr/local/bin/python3 hostile.py 10
