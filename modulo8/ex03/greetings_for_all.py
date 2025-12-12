#!/usr/bin/env python3

def greetings(texto=None):

    if texto == "":
        print("hello, noble stranger")
    elif (isinstance(texto, str)):
        print(f"Hello: {texto}")
    elif (isinstance(texto, int)):
        print(f"ERROR! It was not a name.")

greetings('Alexandra')
greetings('Wil')
greetings()
greetings(42)