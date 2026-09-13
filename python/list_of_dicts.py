def main():
    list = [
        {"name": "Paris", "sex": "Male", "Phone": "6994798600"},
        {"name": "Stefi", "sex": "Female", "Phone": "6994798611"},
    ]
    for person in list:
        print(person["name"])
        print(person["sex"])
        print(person["Phone"])


main()
