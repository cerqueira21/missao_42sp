#!/usr/bin/env python3

def find_the_redheads():

    familia_dupont = {
        "florian":"red",
        "marie": "blond",
        "virginie": "brunette",
        "david": "red",
        "franck": "red"
    }


    for name, cor in familia_dupont.items():
        if cor == "red":
            similar = list(filter(name,cor == name,cor))
    print (similar)

find_the_redheads()

