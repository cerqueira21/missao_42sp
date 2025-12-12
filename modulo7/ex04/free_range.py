#!/usr/bin/env python3

import sys

if len(sys.argv) != 3:
    print("none")
else:
    num1 = int(sys.argv[1])
    num2 = int(sys.argv[2])

    if num1 <= num2:
        new_array = list(range(num1, num2 +1))
        print(new_array)
    elif num1 >= num2:
        #new_array = list(range(num1, num2 -1, -1))
        print("o primeiro numero deve ser menor que o segundo")