names = ["Kelly", "David", "John"]

name = input("Name: ")

for n in names:
    if name == n:
        print("Found")
        break
else:
    print("Not found")

#   Note: The else block will NOT be executed if the loop is stopped by a break statement.
