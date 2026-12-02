import itertools 
import sys
from collections import Counter

waypoints = "roygbv"

def from_x_to_y(x,y):
    wp_iter = iter(itertools.cycle(waypoints))
    while next(wp_iter) != x:
        ...
    d = 1
    while next(wp_iter) != y:
        d += 1
    return d
    
def pre_calc_dists():
    dists = ({(x,y):from_x_to_y(x,y) for y in waypoints for x in waypoints})
    return dists

def b_program(program):
    c = Counter(program)
    return ''.join([wp * c[wp] for wp in 'rvbgyo'])

def prog_dist_1(program):
    'straight forward calculation, just step through one at a time'
    wp_iter = iter(itertools.cycle(waypoints))
    d = 0
    next(wp_iter) #go to the initial position

    for p in program:
        for c in wp_iter:
            d += 1            
            if p == c:
                break
    return d

pc_dists = pre_calc_dists()

def prog_dist_2(program):
    'if I am at c, the distance to d is always the same, and we worked it out already'
    c = waypoints[0]
    d = 0
    for p in program:
        d +=  pc_dists[(c,p)]
        c = p
    return d

for l in sys.stdin:
    program = l.rstrip()

    a = prog_dist_1(program)
    b = prog_dist_1(b_program(program))
                      
    print(a,b)
