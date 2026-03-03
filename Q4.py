def longest_word_starting_with_c(file_name):

    try:
        fp = open(file_name, "r")

        longest = ""    # Store the longest word found so far

        for line in fp:
            words = line.split()

            for word in words:
                if word.lower().startswith("c"):
                    if len(word) > len(longest):
                        longest = word

        fp.close()

        return longest

    except:
        print("Error opening file")


# CALL THE FUNCTION
print(longest_word_starting_with_c("Cat.txt"))