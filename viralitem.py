from collections import Counter
counter=Counter()

while True:
    print("\n1. Enter the item : ")
    print("2. show item : ")
    print("3. Exit")
    choose=int(input("Enter the choose : "))
    match choose:
        case 1:
            viral=input("Enter the item : ")
            counter[viral]+=1
        case 2:
            for item,counter in counter.most_common(3):
                print(counter,item)
        case 3:
            print("exit")
            break
        case _:
            print("Deault value")