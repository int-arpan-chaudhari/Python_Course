age = int(input("please enter your age: "))
day = input("Do you need to book a ticket on Wednesday? (yes/no): ").lower()


# if age < 18:
#     if day == "yes":
#         print("8$ - 2$ = 6$ ")

#     else :
#         print("8$")
# else :
#     if day == "yes" :
#         print("12$ - 2$ = 10$")
#     else :
#         print("12$")


price = 12 if age > 18 else 8

if day == "yes":
    price -= 2

print(f"Ticket price is equal to {price}")