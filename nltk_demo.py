import nltk
from nltk.tokenize import word_tokenize
from nltk.corpus import stopwords

nltk.download("punkt_tab", quiet=True)
nltk.download("stopwords", quiet=True)

tokens = word_tokenize("This is a very useful cloud computing course.")
filtered = [w for w in tokens if w.lower() not in stopwords.words("english")]

print("Tokens:", tokens)
print("Filtered:", filtered)
