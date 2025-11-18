# number of words in sentence
def word_count(sentence):
    word_list = sentence.split()
    print(word_list)
    return len(word_list)

sentence = input("post a sentence :")
word_counts=word_count(sentence)
print("The number of word in your given sentence is :",word_counts)