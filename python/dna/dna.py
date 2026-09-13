import csv
import sys


def main():

    # TODO: Check for command-line usage
    if len(sys.argv) != 3:
        sys.exit(
            "Wrong format of command. Please type as: python [script.py] [filename.csv] [text.txt]"
        )

    # TODO: Read database file into a variable
    rows = []
    try:
        with open(sys.argv[1]) as strr:
            reader = csv.DictReader(strr)
            fields = reader.fieldnames  # fields = ["name", "TCCG", "AGGT"...]
            for row in reader:
                rows.append(row)
                # rows = [{"name":"Alice", "AGAT":"5" etc}, {....}, {...}]
    except FileNotFoundError:
        sys.exit("CSV Database file not found")

    # TODO: Read DNA sequence file into a variable
    try:
        with open(sys.argv[2]) as file:
            sequence = file.read()
            # sequence = ATACGCTTA....
    except FileNotFoundError:
        sys.exit("Sequence text to be identified was not found")

    # TODO: Find longest match of each STR in DNA sequence
    results = {}  # It will store a dict in the form: {"ATTC":5, "GTTA":4..}
    for field in fields[1:]:
        buffer = str(longest_match(sequence, field))
        results[field] = buffer
    # print(results)

    # TODO: Check database for matching profiles
    match = False
    for i in rows:
        count = 0
        for field in fields[1:]:
            if i[field] == results[field]:
                count += 1
            else:
                break
        if count == len(fields) - 1:
            print(i["name"])
            match = True
    if match == False:
        print("No match")


def longest_match(sequence, subsequence):
    """Returns length of longest run of subsequence in sequence."""
    # sequence will be the variable "sequence" that has stored the contents of text.txt (sequence = ATTAGCGATAT)
    # subsequence will be each STR (AGAT, ATTAG etc.) that will be parsed from the "rows" list that has a list of dictionaries
    # Initialize variables
    longest_run = 0
    subsequence_length = len(subsequence)
    sequence_length = len(sequence)

    # Check each character in sequence for most consecutive runs of subsequence
    for i in range(sequence_length):
        # Initialize count of consecutive runs
        count = 0

        # Check for a subsequence match in a "substring" (a subset of characters) within sequence
        # If a match, move substring to next potential match in sequence
        # Continue moving substring and checking for matches until out of consecutive matches
        while True:

            # Adjust substring start and end
            start = i + count * subsequence_length
            end = start + subsequence_length

            # If there is a match in the substring
            if sequence[start:end] == subsequence:
                count += 1

            # If there is no match in the substring
            else:
                break

        # Update most consecutive matches found
        longest_run = max(longest_run, count)

    # After checking for runs at each character in sequence, return longest run found
    return longest_run


main()
