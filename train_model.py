import joblib
import pandas as pd

from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.model_selection import train_test_split
from sklearn.naive_bayes import MultinomialNB

from sklearn.metrics import (
    accuracy_score,
    classification_report,
    confusion_matrix
)

# ==========================================
# 1. LOAD DATASET
# ==========================================

df = pd.read_csv("dataset/preprocessed_emails.csv")

print("Dataset Loaded Successfully!")
print("Total Emails:", len(df))


# ==========================================
# 2. SELECT INPUT AND OUTPUT
# ==========================================

X = df["cleaned_text"].fillna("")

y = df["label"]


# ==========================================
# 3. SPLIT DATASET
# ==========================================

X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.20,
    random_state=42,
    stratify=y
)

print("\n========== DATA SPLITTING ==========")

print("Training Emails:", len(X_train))
print("Testing Emails:", len(X_test))


# ==========================================
# 4. TF-IDF FEATURE EXTRACTION
# ==========================================

vectorizer = TfidfVectorizer(
    max_features=5000,
    stop_words="english"
)

X_train_tfidf = vectorizer.fit_transform(X_train)

X_test_tfidf = vectorizer.transform(X_test)


# ==========================================
# 5. TRAIN MODEL
# ==========================================

model = MultinomialNB()

model.fit(X_train_tfidf, y_train)

print("\nModel Training Completed!")


# ==========================================
# 6. PREDICTIONS
# ==========================================

y_pred = model.predict(X_test_tfidf)


# ==========================================
# 7. MODEL EVALUATION
# ==========================================

accuracy = accuracy_score(y_test, y_pred)

print("\n========== MODEL EVALUATION ==========")

print("Model Accuracy:", round(accuracy * 100, 2), "%")

print("\nClassification Report:")

print(classification_report(y_test, y_pred))

print("\nConfusion Matrix:")

print(confusion_matrix(y_test, y_pred))


print("\n========== MODEL TRAINING COMPLETED ==========")

# ==========================================
# 8. SAVE TRAINED MODEL
# ==========================================

joblib.dump(model, "models/spam_model.pkl")

joblib.dump(vectorizer, "models/tfidf_vectorizer.pkl")

print("\nModel Saved Successfully!")
print("Saved Files:")
print("1. models/spam_model.pkl")
print("2. models/tfidf_vectorizer.pkl")