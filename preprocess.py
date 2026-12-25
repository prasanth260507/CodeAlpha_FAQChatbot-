import nltk
from nltk.corpus import stopwords
from nltk.stem import PorterStemmer
from nltk.tokenize import word_tokenize

nltk.download("punkt_tab", quiet=True)
nltk.download("stopwords", quiet=True)

stop_words = set(stopwords.words("english"))
stemmer = PorterStemmer()

def clean_text(text):
    words = word_tokenize(text.lower())
    important = []
    for word in words:
        if word.isalnum() and word not in stop_words:
            important.append(stemmer.stem(word))
    return " ".join(important)

if __name__ == "__main__":
    print(clean_text("How can I track my orders?"))