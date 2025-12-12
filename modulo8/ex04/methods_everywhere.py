#!/usr/bin/env python3

import sys

if len(sys.argv) < 2:
    print("none")

else:
    def shrink():
        for parameter in sys.argv[1:]:
            if len(parameter) > 8:
                return print(parameter[:8])

    def enlarge():
        for parameter in sys.argv[1:]:
            if len(parameter)<= 8:
                print(parameter.ljust(8, "Z"))
        

    enlarge()
    shrink()