#!/usr/bin/env python3
num = int(input("Digite um numero: "))
count = 0

while count <= 10:
	print (f"{count} X {num} = {num * count}")
	count += 1
print ("Loop encerrado")