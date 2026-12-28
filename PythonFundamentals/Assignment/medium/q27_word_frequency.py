# ============================================================
# Question 27 | Medium
# Topic: Dictionaries
# ============================================================
#
# Question:
# Accept a sentence, split it into words, and print the frequency of each word. Print words in the order they first appear. Use lowercase words.
#
# Input:
# python is easy and python is powerful
#
# Output:
# python: 2
# is: 2
# easy: 1
# and: 1
# powerful: 1
#
# ============================================================
#
# Complete:
# 1. The function / class below
# 2. The Main class below
#
# ============================================================

def word_frequency(sentence):
    # Return a dictionary of word counts in first-seen order.
    frequency={}
    for word in sentence:
        if word in frequency:
            frequency[word]+=1
        else:
            frequency[word]=1
    return frequency
    pass


class Main:
    def run(self):
        # Accept a sentence, call word_frequency, print each word and count.
        s=input().split();
        ans=word_frequency(s);
        for key,value in ans.items():
            print(f"{key}: {value}")
        pass


if __name__ == "__main__":
    Main().run()
