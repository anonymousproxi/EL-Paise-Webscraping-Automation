import nltk
from nltk.corpus import stopwords
from collections import Counter
import re

stop_words = set(stopwords.words('english'))

def analyze_titles(titles):

    words=[]

    for t in titles:
        tokens = nltk.word_tokenize(t.lower())

        for w in tokens:
            if w.isalpha() and w not in stop_words:
                words.append(w)

    freq = Counter(words)

    print("\nMost Common Topics:")
    for word,count in freq.most_common(10):
        print(word,":",count)