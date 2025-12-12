#!/usr/bin/env python3

def array_de_nomes():
    pessoas = {
        "jean":"valjean",
        "Grace": "hopper",
        "Xavier": "niel",
        "fifi": "brindacier"
    }
    
    pessoas_list = []
    for name, sobrenome in pessoas.items():
        pessoas_list.append(name.capitalize() + " " + sobrenome.capitalize())
    print(pessoas_list)

array_de_nomes()