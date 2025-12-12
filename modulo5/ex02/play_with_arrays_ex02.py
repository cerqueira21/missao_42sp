#!/usr/bin/env python3

orig_array = [2, 8, 9, 48, 8, 22, -12, 2]
new_array = []

for i in orig_array:
    if i > 5:
        new_array.append(i + 2)

print("orig_array", orig_array)
print("new_array", new_array) 
