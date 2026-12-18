import pandas as pd

# ==========================================
# 1. LOAD DATASET
# ==========================================

df = pd.read_csv("dataset/combined_enron.csv")

print("Original Dataset Shape:", df.shape)


# ==========================================
# 2. CHECK MISSING VALUES
# ==========================================

print("\nMissing Values:")
print(df.isnull().sum())


# ==========================================
# 3. REMOVE DUPLICATE RECORDS
# ==========================================

print("\nDuplicate Records Before Cleaning:")
print(df.duplicated().sum())

df = df.drop_duplicates()

print("\nDataset Shape After Removing Duplicates:")
print(df.shape)

print("Duplicate Records After Cleaning:")
print(df.duplicated().sum())


# ==========================================
# 4. REMOVE EMPTY EMAILS
# ==========================================

df = df.dropna(subset=["text"])

df = df[df["text"].astype(str).str.strip() != ""]


# ==========================================
# 5. CLEAN EMAIL TEXT
# ==========================================

df["text"] = df["text"].astype(str).str.strip()

df["label"] = df["label"].str.lower().str.strip()

# Remove duplicates again after text cleaning
df = df.drop_duplicates()

print("\nDuplicate Records After Final Cleaning:")
print(df.duplicated().sum())

print("\nFinal Dataset Shape:")
print(df.shape)

df.to_csv("dataset/cleaned_emails.csv", index=False)
# ==========================================
# 6. CHECK FINAL DATASET
# ==========================================

print("\nFinal Dataset Shape:")
print(df.shape)

print("\nFinal Missing Values:")
print(df.isnull().sum())

print("\nFinal Duplicate Records:")
print(df.duplicated().sum())


# ==========================================
# 7. SAVE CLEANED DATASET
# ==========================================

df.to_csv(
    "dataset/cleaned_emails.csv",
    index=False
)

print("\nCleaned dataset saved successfully!")

print("\n========== DATA CLEANING COMPLETED ==========")