import pandas as pd
from sklearn.feature_extraction.text import TfidfVectorizer

# ==========================================
# 1. LOAD PREPROCESSED DATASET
# ==========================================

df = pd.read_csv("dataset/preprocessed_emails.csv")

print("Dataset Loaded Successfully!")
print("Total Emails:", len(df))


# ==========================================
# 2. SELECT EMAIL TEXT
# ==========================================

X = df["cleaned_text"].fillna("")


# ==========================================
# 3. CREATE TF-IDF VECTORIZER
# ==========================================

vectorizer = TfidfVectorizer(
    max_features=5000,
    stop_words="english"
)


# ==========================================
# 4. CONVERT TEXT INTO NUMBERS
# ==========================================

X_tfidf = vectorizer.fit_transform(X)


# ==========================================
# 5. DISPLAY RESULTS
# ==========================================

print("\n========== TF-IDF ANALYSIS ==========")

print("Original Dataset Shape:", X.shape)

print("TF-IDF Matrix Shape:", X_tfidf.shape)

print("\nTotal Features:", len(vectorizer.get_feature_names_out()))

print("\nFirst 20 Features:")

print(vectorizer.get_feature_names_out()[:20])


# ==========================================
# 6. DISPLAY SAMPLE MATRIX
# ==========================================

print("\nTF-IDF Matrix Sample:")

print(X_tfidf[:3].toarray())


print("\n========== TF-IDF COMPLETED ==========")