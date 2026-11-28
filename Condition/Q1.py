age = int(input("Please enter your age: "))


if age < 13:
    print("You are a child.")
elif 13 <= age < 20:
    print("You are a teenager")
elif 20 <= age < 60:
    print("You are a Adult")
else:
    print("You are a Senior")

