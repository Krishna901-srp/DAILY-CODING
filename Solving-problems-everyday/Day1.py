#Writing the code to find the longest word in a sentence
input_sentence = input("Enter a sentence: ")
def find_longest_word(sentence):
    words = sentence.split()
    longest_word = ""
    for word in words:
        if len(word) > len(longest_word):
            longest_word = word
    return longest_word
result = find_longest_word(input_sentence)
print("The longest word is:", result)
#End of the code

#This code takes a sentence as input and finds the longest word in that sentence by splitting the sentence into words and comparing their lengths.
#Day 1
