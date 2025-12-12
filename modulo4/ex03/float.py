#!/usr/bin/env python3
num =  input("Digite um numero: ")
num_float = float(num)

if num_float.is_integer():
    print(f"O numero {num} e um inteiro")
else:
    print(f"O numero {num} e um decimal")