import nltk
import string
import re
from nltk.corpus import stopwords
from nltk.tokenize import word_tokenize
from nltk.stem import WordNetLemmatizer
import spacy

nltk.download('punkt')
nltk.download('stopwords')
nltk.download('wordnet')

stop_words = set(stopwords.words('english'))
lemmatizer = WordNetLemmatizer()
nlp = spacy.load("en_core_web_sm")

with open("/Users/kadysmyrza/simple prprocessing NLP/raw_text.txt", "r") as file:
    raw_text = file.read()

text = raw_text.lower()

cleaned_text = re.sub(r'^[a-zA-Z\s]', '', text)

word_tokens = nltk.word_tokenize(cleaned_text)
filtered = [word for word in word_tokens if word not in stop_words]
lemitized_tokens = [lemmatizer.lemmatize(word) for word in filtered]

print(lemitized_tokens)