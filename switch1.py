choose=int(input("1. Tuple\n2. List\n3. Set\n4. dict\n5.frozenset\n Enter the value : "))
match choose:
    case 1:
        t=(1,2,3,4,5)
        print(type(t))
    case 2:
        l=[1,2,3,4,5]
        print(type(l))
    case 3:
        s={1,2,3,4,5}
        print(type(s))
    case 4:
        d={
            "name" : "kishan",
            "age" : 20 
        }
        print(type(d))
    case 5:
        f=frozenset({1,2,3,4,5})
        print(type(f))
    case _:
        print("Invalid Number")
    
        
            