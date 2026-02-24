while True:
    word = input("Enter a string (or 'exit' to quit): ").lower()

    if word == 'exit':
        print("Exiting the program.")
        break

    print("Length of your string is:", len(word))


    def number_of_vowels(word):
        vowels = "aeiou"
        count_vowels = 0
        for x in word:
            if x in vowels:
                count_vowels += 1
        return count_vowels


    result = number_of_vowels(word)
    print("Number of vowels: ", result)


    def adjacent_characters(word):
        ok = False
        for i in range(len(word) - 1):
            if word[i] == word[i + 1]:
                ok = True
        return ok


    result = adjacent_characters(word)
    print("Any identical adjacent characters: ", result)


    def same_symbols(word):
        ok = True
        for i in range(len(word) - 1):
            if word[i] != word[i + 1]:
                ok = False
        return ok


    result = same_symbols(word)
    print("Are all the symbols the same: ", result)


    def count_changes(word):
        change_count = 0
        for i in range(len(word) - 1):
            if word[i] != word[i + 1]:
                change_count += 1
        return change_count


    result = count_changes(word)
    print("Number of character changes: ", result)





