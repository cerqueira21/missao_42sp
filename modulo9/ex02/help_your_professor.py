#!/usr/bin/env python3

def average(dicionario):
    return sum(dicionario.values())/ len(dicionario)

class_3B = {
    "marine": 18,
    "jean": 15,
    "coline": 8,
    "luc": 9
}

class_3C = {
    "quentin": 17,
    "julie": 15,
    "marc": 8,
    "stephanie": 13
}

print(f"Avarege for class 3B: {average(class_3B)}")
print(f"Avarege for class 3C: {average(class_3C)}")