import sys
from cs50 import get_int  # type: ignore[import-untyped]


def check_num(card):  # will return either "INVALID", "AMEX", "MASTERCARD", "VISA"
    length = len(str(card))
    # AMEX Checking
    if length == 15 and (
        "".join((str(card))[0:2]) == "34" or "".join((str(card))[0:2]) == "37"
    ):
        return "AMEX"
    # MASTERCARD Checking
    elif length == 16 and "".join((str(card))[0:2]) in ["51", "52", "53", "54", "55"]:
        return "MASTERCARD"
    # VISA checking
    elif (length == 13 or length == 16) and str(card)[0] == "4":
        return "VISA"
    else:
        return "INVALID"


def luhn(card):  # Will return bool
    temp = card
    odd = (
        []
    )  # Will hold numbers of card starting frotm the second-to-last digit, up to the first, IF the first, every other digit
    sum_odd = 0
    even = (
        []
    )  # WIll hold numbers of card starting from the last digit, up to the first, if the first, every other digit
    sum_even = 0
    i = 0
    while temp != 0:
        if i % 2 != 0:
            odd.append(temp % 10)
        else:
            even.append(temp % 10)
        i += 1
        temp = temp // 10

    for i in range(len(odd)):
        if odd[i] * 2 > 9:
            odd[i] = (odd[i] * 2) % 10 + (odd[i] * 2) // 10
        else:
            odd[i] = 2 * odd[i]
        sum_odd += odd[i]
    for i in range(len(even)):
        sum_even += even[i]
    sum = sum_even + sum_odd
    if sum % 10 == 0:
        return True
    else:
        return False


def main():
    card = get_int("Give card:")
    if check_num(card) == "INVALID":
        sys.exit("INVALID")
    if luhn(card) == False:
        sys.exit("FINVALID")
    else:
        print(f"{check_num(card)}")


if __name__ == "__main__":
    main()
