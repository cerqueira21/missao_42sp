#!/usr/bin/env python3
count = 0
while count <= 10:
    print(f"Table of {count}: ", end= " ")
    
    i = 0
    while i <= 10:
        print(count * i, end = " ")
        i+= 1
    print()
    count += 1
print("fim")