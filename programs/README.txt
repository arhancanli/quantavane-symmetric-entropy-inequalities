chords_exact.py   Python 3.9 or newer, standard library only, less than one second.

It works with integers and fractions, never with floating point numbers. The random examples are fixed by a seed.
Part 1    The weights w of equation (1) reproduce L (Lemma 5), for random symmetric functions L on 2 to 10 points.
Part 2    The least cut of the graph of cells equals the least pairing of the end points (Proposition 6), for random weights
          on 4, 5 and 6 points and all unions J of elementary intervals.
Part 3    Monogamy and the cyclic inequalities for five and seven parties, for random weights on up to 12 points.
Control A Some weights are negative: the program must find violated inequalities.
Control B One test line is left out of the graph: the program must find wrong cuts.
Control C A wrong inequality (last term counted twice): the program must find it violated.

run_and_check.sh  runs a command and accepts it only if the output ends with exactly one line RESULT ALL CHECKS PASSED.
Use:  ./run_and_check.sh python3 chords_exact.py

The proofs in the paper do not depend on the program. It does not compute extremal surfaces.
