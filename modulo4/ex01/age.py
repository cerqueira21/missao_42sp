#!/usr/bin/env python3
idade = int(input("Digite sua idade: "))

print (f"Atualmente voce tem {idade} anos de idade.")

count = 10
while count <= 30:
	print(f"em {count} anos, voce tera {idade+count} anos de idade")
	count += 10
print()