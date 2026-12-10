
# =====================================
# STEP 1: IMPORT LIBRARIES
# =====================================

from joblib import load, dump
from sklearn.naive_bayes import MultinomialNB
from sklearn.metrics import accuracy_score, classification_report


# =====================================
# STEP 2: LOAD PREPARED DATA
# =====================================

X_train, X_test, y_train, y_test, tfidf = load(
    "data/processed/news_data.pkl"
)

print("Prepared data loaded successfully!")


# =====================================
# STEP 3: CREATE MODEL
# =====================================

model = MultinomialNB()

print("Naive Bayes model created!")


# =====================================
# STEP 4: TRAIN MODEL
# =====================================

model.fit(X_train, y_train)

print("Model training completed!")


# =====================================
# STEP 5: TEST MODEL
# =====================================

y_pred = model.predict(X_test)

accuracy = accuracy_score(y_test, y_pred)

print("\nModel Accuracy:", accuracy * 100, "%")


# =====================================
# STEP 6: CLASSIFICATION REPORT
# =====================================

print("\nClassification Report:")

print(classification_report(y_test, y_pred))


# =====================================
# STEP 7: SAVE MODEL
# =====================================

dump(model, "data/processed/naive_bayes_model.pkl")

print("\nModel saved successfully!")
