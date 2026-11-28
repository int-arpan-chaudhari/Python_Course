# s = "arpan"

# n = len(s)

# for i in s:
#     print(i, end=" ")

# print()
# print("*" * 40)

# for i in range(0, n):
#     print(s[i], end=" ")

# print()
# print("*" * 40)

# for i in range(n - 1, -1, -1):
#     print(s[i], end=" ")

# print()
# print("*" * 40)

# for i, ch in enumerate(s):
#     print(f"{i} -> {ch}")



# Loop through dictionary
d = {"a": 1, "b": 2, "c": 3, "d": 4}


print("==================Through Keys() ====================")

for i in d.keys():
    print(f"{i} -> {d[i]}")

print("==================Through items() ====================")
for i in d.items(): # .items() give as key value pair tuple ('a', 1), ('b',2)...
    print(f"{i[0]} -> {i[1]}")

print("==================Through values() ====================")
for i in d.values():
    print(i)

    