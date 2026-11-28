# num = int(input("Please enter a number: "))

# match num :
#     case 10 | 20 | 30 :
#         print(f"matched number {num}")
#     case _:
#         print(f"Unmatched numer {num}")

list = list(map(int,input("Enter element of list: ").split()))

match list:
    case [x,y]:
        print(f"Two element list -> {[x,y]}")
    case [x,y,z]:
        print(f"Three element list -> {[x,y,z]}")
    case _:
        print(f"unknown list formate")