# from cs50 import get_string


def main():
    word = input("Give me a text to evaluate: ")
    result = round(indexed(word))
    if result < 1:
        print("Before Grade 1")
    elif 1 <= result <= 16:
        print(f"Grade {result}")
    else:
        print("Grade 16+")


def indexed(word):
    # Will gather the counts for letters, words and sentences, so:
    letter_count = 0
    word_count = 0
    sentence_count = 0
    sentence = [".", "!", "?"]
    for i in range(len(word)):
        if word[i].isalpha():
            letter_count += 1
        elif word[i] in sentence:
            word_count += 1
            sentence_count += 1
        elif i != 0 and word[i] == " " and word[i - 1] not in sentence:
            word_count += 1
        else:
            continue
    L = letter_count / word_count * 100
    S = sentence_count / word_count * 100
    CLI = 0.0588 * L - 0.296 * S - 15.8
    return CLI


if __name__ == "__main__":
    main()
