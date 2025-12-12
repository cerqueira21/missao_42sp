#!/usr/bin/env python3

import sys

if len(sys.argv) != 2:
    print("none")
else:
    parameter = input("qual era o parametro? : ")

    if parameter == sys.argv[1]:
        print("Good job")
    else:
        print("Noop, sorry...")