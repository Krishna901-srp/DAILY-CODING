#Word frequency counter
from collections import Counter
input = input("Enter a sentence: ")
def frequency_counter(sentence):
    words = sentence.split()
    word_count = Counter(words)
    return word_count
result = frequency_counter(input)
print("Word frequencies:", result)
#End of the code

#This code takes a sentence as input and counts the frequency of each word in that sentence using the Counter class from the collections module.