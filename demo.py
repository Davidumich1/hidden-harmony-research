from math import cos, tau, pi
from itertools import product
def energy(phases, edges):
    return -sum(j*cos(phases[a]-phases[b]) for a,b,j in edges)
def minimum_on_grid(n, edges, bins=36):
    if n<2 or bins<2: raise ValueError("invalid grid")
    best=(float("inf"),())
    for grid in product(range(bins),repeat=n-1):
        phases=(0.0,)+tuple(tau*k/bins for k in grid)
        e=energy(phases,edges)
        if e<best[0]: best=(e,phases)
    return best
if __name__=="__main__":
    for name,edges in (("aligned",[(0,1,1),(1,2,1),(2,0,1)]),
                       ("frustrated",[(0,1,1),(1,2,1),(2,0,-1)])):
        e,p=minimum_on_grid(3, edges)
        print(name, round(e,5), [round(x/pi,5) for x in p])
