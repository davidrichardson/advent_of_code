import sys
import argparse
import os
from itertools import pairwise, combinations

def parse_from_fh(fh):
    tree_coords = set()
    m = 0
    for y, l in enumerate(fh):
        for x, c in enumerate(l.rstrip()):
            if c == '#':
                tree_coords.add((x,y))
                m = max(m,y,x)
    return tree_coords, m+1        

def count_squares(tc,s):
    a = 0 #grid aligned squares
    for x,y in tc:
        m = max(x,y)
        md = s - m
        for i in range(1,md):
            for r in range(i):
                coords = [(x+i-r,y+r),(x-r,y+i+r),(x+i-r,y+i+r)]
                if all(c in tree_coords for c in coords):
                    if r == 0:
                        a+=1

    return a

def distances(tc):
    dists = {}

    def add(p1,p2,d):
        if p1 not in dists:
            dists[p1] = {}
        if d not in dists[p1]:
            dists[p1][d] = set()
        dists[p1][d].add(p2)

    for (x1,y1),(x2,y2) in pairwise(sorted(tc)):
        d = max(abs(x1-x2),abs(y1-y2))

        a = (x1,y1)
        b = (x2,y2)

        add(a,b,d)
        add(b,a,d)

    return dists

def count_squares_2_(tc):
    pw_dists = distances(tc)
    squares = set()

    for p1,inner in pw_dists.items():
        for d,points_at_d_p1 in inner.items():
            for p2 in points_at_d_p1:
                points_at_d_p2 = pw_dists[p2][d]
                i = points_at_d_p1 & points_at_d_p2
                if len(i) == 2:
                    squares.add(tuple(sorted((p1,p2,*i))))

                    
    return len(squares)

def count_squares_2(tc):
    n = 0
    for (x1,y1),(x2,y2) in combinations(tc, 2):
        sx, sy, dx, dy = x1+x2, y1+y2, x2-x1, y2-y1
        if (sx-dy) % 2 or (sy+dx) % 2:
            continue
        p3 = ((sx-dy)//2, (sy+dx)//2)
        p4 = ((sx+dy)//2, (sy-dx)//2)
        if p3 in tc and p4 in tc:
            n += 1
    return n // 2

argparser = argparse.ArgumentParser()
argparser.add_argument('--t', action=argparse.BooleanOptionalAction)
args = argparser.parse_args()

if args.t:
    print('test mode')
    test_dir = './test_input/'
    for (root,dirs,files) in os.walk(test_dir):
        for f in files:
            if f.endswith('.txt'):
                expected_count = int(root[len(test_dir):])
                with open(os.path.join(root,f)) as fh:
                    tree_coords, l = parse_from_fh(fh)
                    a = count_squares(tree_coords,l)
                    b = count_squares_2(tree_coords)
                    print(f'{root}/{f} size: {l}, b_score: {b}, e: {expected_count}, f: {a}, match: {a==expected_count}')
                    
        
else:
    tree_coords, l = parse_from_fh(sys.stdin)
    a = count_squares(tree_coords,l)
    b = count_squares_2(tree_coords)
    print(a,b)