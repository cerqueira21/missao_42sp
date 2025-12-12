#!/usr/bin/env python3

import sys

if len(sys.argv) < 2:
    print("none")
else:
    lista = sys.argv[1:]

    for parametro in lista:
        if not parametro.endswith("ism"):
             print(f"{parametro}ism")
        
           