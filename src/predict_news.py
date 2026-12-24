from text_preprocessing import clean_text
from joblib import load

# Load the best trained model
model = load("data/processed/best_model.pkl")

# Load the TF-IDF vectorizer
X_train, X_test, y_train, y_test, tfidf = load(
    "data/processed/news_data.pkl"
)

# Category names
categories = {
    0: "World",
    1: "Sports",
    2: "Business",
    3: "Sci/Tech"
}

# Take news input
news = input("Enter a news headline or article: ")

# Convert news into TF-IDF features
cleaned_news = clean_text(news)

news_tfidf = tfidf.transform([cleaned_news])
# Predict category
prediction = model.predict(news_tfidf)[0]

# Get estimated probabilities
probabilities = model.predict_proba(news_tfidf)[0]

# Display results
print("\nPredicted Category:", categories[prediction])

print("\nCategory Probabilities:")

for category_id, probability in enumerate(probabilities):
    print(f"{categories[category_id]}: {probability * 100:.2f}%")