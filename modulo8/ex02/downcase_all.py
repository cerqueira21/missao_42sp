#!/usr/bin/env python3



def downcase_it():
    import sys
    if len(sys.argv) < 2:
        print("none")
    else:
        for parameter in sys.argv[1:]:
            downcase = parameter.lower()
            print(downcase)
        
downcase_it()