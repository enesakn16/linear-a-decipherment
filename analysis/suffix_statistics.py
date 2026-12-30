"""Exact upper-tail Fisher test for archived exploratory tables."""
from math import comb

def fisher_upper(a, b, c, d):
    n, k, m = a+b+c+d, a+c, a+b
    return sum(comb(k,x)*comb(n-k,m-x) for x in range(max(a,0,m-(n-k)),min(k,m)+1))/comb(n,m)

if __name__ == "__main__":
    for name, t in [("reported", (4,2,82,567)), ("alias sensitivity", (3,3,82,566)), ("TI", (5,25,81,544))]:
        p = fisher_upper(*t)
        a,b,c,d=t
        print(name, "OR", a*d/(b*c), "p", p, "Bonferroni", min(1,51*p))
