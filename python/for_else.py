names = ["Kelly", "David", "John"]

name = input("Dwse onoma: ")

for metavliti in names:
    if name == metavliti:
        print("Found")
        break
else:
    print("Not found")

#   Note: The else block will NOT be executed if the loop is stopped by a break statement.
