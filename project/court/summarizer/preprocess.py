import nltk
import string
from nltk.corpus import stopwords

def preprocess_text(text):
    sentences = nltk.sent_tokenize(text)
    cleaned_sentences = []

    for sentence in sentences:
        sentence = sentence.lower()
        sentence = sentence.translate(str.maketrans('', '', string.punctuation))
        words = sentence.split()
        words = [w for w in words if w not in stopwords.words('english')]
        cleaned_sentences.append(" ".join(words))

    return sentences, cleaned_sentences
