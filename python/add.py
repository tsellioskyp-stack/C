while True:
    try:
        x = int(input("Give x: "))
        break
    except ValueError:
        print("Wrong type of data, input only numbers!")
while True:
    try:
        y = int(input("Give y: "))
        break
    except ValueError:
        print("Wrong type of data, input only numbers!")
print(f"Sum is {x + y}")
