#!/usr/bin/env python3
num = int(input("digite um numero: "))
count = num

if num <= 25:
	while count <= 25:
		print (f"contagem: {count}")
		count += 1
	print ("Loop encerrado")
else:
	print ("ERROR O NUMERO NAO PODE SER MAIOR QUE 25")
