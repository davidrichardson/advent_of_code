import itertools 
import sys
from collections import Counter

waypoints = "roygbv"

def b_program(program):
    c = Counter(program)
    return ''.join([wp * c[wp] for wp in 'rvbgyo'])

def distance(program):
    wp_iter = iter(itertools.cycle(waypoints))
    d = 0
    next(wp_iter) #go to the initial position

    for p in program:
        for c in wp_iter:
            d += 1            
            if p == c:
                break
    return d

for l in sys.stdin:
    program = l.rstrip()

    a = distance(program)
    b = distance(b_program(program))
                      
    print(a,b)
    