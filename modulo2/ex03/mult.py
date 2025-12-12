#!/usr/bin/env python3
num1 = int(input("Digite o primeiro numero: "))
print (num1)
num2 = int(input("Digite o segudo numero: "))
print (num2)

result = (num1*num2)

print(f"{num1} x {num2} = {result}")

if result > 0:
	print ("este numero e positivo")
elif result < 0:
	print ("este numero e negativo")
else:
	print ("este numero e positivo e negativo")
