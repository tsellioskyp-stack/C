from cs50 import get_int


def main():
    # will print a mario-styled pyramid
    while True:
        height = get_int("Height: ")
        if height <= 0 or height > 8:
            print("Invalid Value! Please type again")
        else:
            break
    for j in range(height):
        if j != height - 1:
            print(" " * (height - 1 - j) + (j + 1) * "#" + "  " + (j + 1) * "#")
        else:
            print(" " * (height - 1 - j) + (j + 1) * "#" + "  " + (j + 1) * "#")


if __name__ == "__main__":
    main()
