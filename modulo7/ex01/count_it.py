#!/usr/bin/env python3

import sys

if len(sys.argv) < 2:
    print("none")
else:
    count_paraments = len(sys.argv[1:])
    print(f"Parameters: {count_paraments}")


    for i in sys.argv[1:]:
        count_len = len(i)
        print(f"{i}: {count_len}")

    print()    