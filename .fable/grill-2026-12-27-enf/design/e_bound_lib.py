import numpy as np
def ar(r, n, tau, rms):
    a = np.exp(-1/tau); e = r.standard_normal(n)*np.sqrt(1-a*a); e[0] = r.standard_normal(); x = np.empty(n); x[0] = e[0]
    for i in range(1, n): x[i] = a*x[i-1]+e[i]
    return rms*x
grid = lambda r, n: ar(r, n, 20, .7)+ar(r, n, 300, .7)           # rms about 1, fast and slow parts
TAUS = (2, 10, 40, 150, 600)
warp = lambda r, n: sum(ar(r, n, t, 1/np.sqrt(len(TAUS))) for t in TAUS)
