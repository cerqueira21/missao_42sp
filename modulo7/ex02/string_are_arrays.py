#!/usr/bin/env python3

import sys

if len(sys.argv) != 2:
    print ("none")
else:
    parameters = sys.argv[1]
    if "z" not in parameters:
        print("none")
    else:
        for caracter in parameters:
            if caracter == "z":
                print("z", end="")
        print()