#!/usr/bin/env python3
cond = input("DIGITE START para comecar e STOP para parar: ")
if cond == "stop":
    print("conversa encerrada")
elif cond == "start":
    input("o que voce tem a dizer? :")
    while cond != "stop":
        cond = input("gostaria de dizer algo a mais? :")
    print("conversa encerrada!")
else:
    print("palavra Invalida")