#!/usr/bin/env python3

import sys

if len(sys.argv) != 3 :
    print("none")
else:
    one_parament = sys.argv[1]
    two_parament = sys.argv[2]
    
    count = 0
    for p1 in two_parament.split():
        if p1 == one_parament:
            count += 1  
    if count == 0:
        print("none")
    else:   
        print(count)