from joblib import dump
import os
import pandas as pd
import re
import nltk

from nltk.corpus import stopwords
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.model_selection import train_test_split

# Download English stop words
nltk.download('stopwords')

# ==========================================
# 1. LOAD DATASET
# ==========================================

df = pd.read_parquet("data/raw/ag_news_train.parquet")

print("Dataset Shape:", df.shape)

# ==========================================
# 2. DATASET EXPLORATION
# ==========================================

print("\nCategory Distribution:")
print(df['label'].value_counts().sort_index())

print("\nMissing Values:")
print(df.isnull().sum())

# ==========================================
# 3. TEXT PREPROCESSING
# ==========================================

df['clean_text'] = df['text'].str.lower()

# Replace punctuation with spaces
df['clean_text'] = df['clean_text'].apply(
    lambda text: re.sub(r'[^a-zA-Z0-9\s]', ' ', text)
)

# Remove extra spaces
df['clean_text'] = df['clean_text'].str.split().str.join(' ')

# Remove stop words
stop_words = set(stopwords.words('english'))

df['clean_text'] = df['clean_text'].apply(
    lambda text: ' '.join(
        word for word in text.split()
        if word not in stop_words
    )
)

# Tokenization
df['tokens'] = df['clean_text'].str.split()

# Word count
df['word_count'] = df['tokens'].str.len()

# ==========================================
# 4. DISPLAY PREPROCESSING RESULTS
# ==========================================

print("\nOriginal Text:")
print(df['text'].iloc[0])

print("\nCleaned Text:")
print(df['clean_text'].iloc[0])

print("\nTokenized Text:")
print(df['tokens'].iloc[0])

print("\nWord Count:")
print(df['word_count'].iloc[0])

# ==========================================
# 5. TRAIN-TEST SPLIT
# ==========================================

X = df['clean_text']
y = df['label']

X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.20,
    random_state=42,
    stratify=y
)

print("\nTraining Articles:", len(X_train))
print("Testing Articles:", len(X_test))

# ==========================================
# 6. TF-IDF FEATURE EXTRACTION
# ==========================================

tfidf = TfidfVectorizer(max_features=10000)

X_train_tfidf = tfidf.fit_transform(X_train)
X_test_tfidf = tfidf.transform(X_test)

print("\nTF-IDF Training Shape:", X_train_tfidf.shape)
print("TF-IDF Testing Shape:", X_test_tfidf.shape)

print("\nData Preparation Completed!")
# Save prepared data
os.makedirs("data/processed", exist_ok=True)

dump(
    (X_train_tfidf, X_test_tfidf, y_train, y_test, tfidf),
    "data/processed/news_data.pkl"
)

print("Prepared data saved successfully!")