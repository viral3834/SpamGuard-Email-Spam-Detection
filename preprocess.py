import pandas as pd
import re
import string

# ==========================================
# 1. LOAD CLEANED DATASET
# ==========================================

df = pd.read_csv("dataset/cleaned_emails.csv")

print("Dataset Loaded Successfully!")
print("Total Emails:", len(df))


# ==========================================
# 2. TEXT CLEANING FUNCTION
# ==========================================

def clean_text(text):

    # Convert text into lowercase
    text = text.lower()

    # Remove URLs containing http or www
    text = re.sub(r"http\S*|www\S*", "", text)

    # Remove email addresses
    text = re.sub(r"\S+@\S+", "", text)

    # Remove spaced URL fragments such as "http www example com"
    text = re.sub(r"\bhttp\s+www\s+\S+(?:\s+\S+)*", "", text)

    # Remove punctuation
    text = text.translate(str.maketrans("", "", string.punctuation))

    # Remove numbers
    text = re.sub(r"\d+", "", text)

    # Remove extra spaces
    text = re.sub(r"\s+", " ", text).strip()

    return text


# ==========================================
# 3. APPLY TEXT CLEANING
# ==========================================

df["cleaned_text"] = df["text"].apply(clean_text)


# ==========================================
# 4. COMPARE ORIGINAL AND CLEANED TEXT
# ==========================================

print("\n========== TEXT CLEANING EXAMPLE ==========")

print("\nOriginal Email:")
print(df["text"].iloc[0])

print("\nCleaned Email:")
print(df["cleaned_text"].iloc[0])


# ==========================================
# 5. SAVE PREPROCESSED DATASET
# ==========================================

df.to_csv("dataset/preprocessed_emails.csv", index=False)

print("\nPreprocessed Dataset Saved Successfully!")

print("Final Dataset Shape:", df.shape)

print("\n========== PREPROCESSING COMPLETED ==========")