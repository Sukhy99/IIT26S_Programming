DELMITER = ','

def collectionWord():
    words = []
    while True:
        word = input("Insert word (empty stops): ")
        if word == "":
            break
        if words == "":
            words = word
        else:
            words += DELMITER + word
    return words

def analyseWords(words):
    if words == "":
        amount = 0
        charecters = 0
    else:
        delimiters = words.count(DELMITER)
        amount = delimiters + 1
        charecters = len(words) - delimiters
    if amount > 0:
        average = charecters / amount
    else:
        average = 0

    print(f" - {amount} Words")
    print(f" - {charecters} Charecters")
    print(" - {:.2f} Average word length".formate(average))

def main():
    print("Program starting.")
    words = collectionWord()
    analyseWords(words)
    print("\nProgram ending.")

    main()