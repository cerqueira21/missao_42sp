#!/usr/bin/env python3
password = "1234"

your_password = input("Digite sua senha: ")

if your_password == password:
	print (your_password)
	print ("ACESSO CONCEDIDO")
else:
	print (your_password)
	print ("ACESSO NEGADO")
