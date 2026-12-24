import re
from nltk.corpus import stopwords

# Load English stopwords
stop_words = set(stopwords.words("english"))


def clean_text(text):

    # Convert to lowercase
    text = text.lower()

    # Remove punctuation
    text = re.sub(r'[^a-zA-Z0-9\s]', ' ', text)

    # Remove extra spaces
    text = ' '.join(text.split())

    # Remove stopwords
    text = ' '.join(
        word for word in text.split()
        if word not in stop_words
    )

    return text