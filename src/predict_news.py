from joblib import load

# Load trained model and TF-IDF vectorizer
model = load("data/processed/naive_bayes_model.pkl")

X_train, X_test, y_train, y_test, tfidf = load(
    "data/processed/news_data.pkl"
)

# Ask user for news text
news = input("Enter a news headline or article: ")

# Convert text into TF-IDF features
news_tfidf = tfidf.transform([news])

# Predict category
prediction = model.predict(news_tfidf)

# Category names
categories = {
    0: "World",
    1: "Sports",
    2: "Business",
    3: "Sci/Tech"
}

print("Predicted Category:", categories[prediction[0]])