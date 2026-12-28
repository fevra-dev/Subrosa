I=("nothing done" "--always" "bands 1-12 + all above 700, 16 ms" "everything, 16 ms")
/usr/local/bin/python3 whole.py 10 -28 50.6 10 "${I[@]}"
/usr/local/bin/python3 whole.py 20 -300 60 60 "nothing done" "bands 1-12 + all above 700, 16 ms" "everything, 16 ms"
