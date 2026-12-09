import nltk
from nltk.stem import PorterStemmer, WordNetLemmatizer
from nltk.tokenize import word_tokenize

nltk.download("punkt_tab", quiet=True)
nltk.download("wordnet", quiet=True)

tokens = word_tokenize("Students are studying studies and running programs.")
print("Stemming:", [PorterStemmer().stem(w) for w in tokens])
print("Lemmatization:", [WordNetLemmatizer().lemmatize(w) for w in tokens])
