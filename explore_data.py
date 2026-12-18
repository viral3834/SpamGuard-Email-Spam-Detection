import pandas as pd

# ==========================================
# 1. LOAD CLEANED DATASET
# ==========================================

df = pd.read_csv("dataset/cleaned_emails.csv")

print("\n========== SPAMGUARD DATASET ANALYSIS ==========")


# ==========================================
# 2. BASIC DATASET EXPLORATION
# ==========================================

print("\n----- FIRST 5 EMAILS -----")
print(df.head())

print("\n----- DATASET SHAPE -----")
print("Rows:", df.shape[0])
print("Columns:", df.shape[1])

print("\n----- COLUMN NAMES -----")
print(df.columns.tolist())

print("\n----- DATASET INFORMATION -----")
df.info()


# ==========================================
# 3. DATA QUALITY ANALYSIS
# ==========================================

print("\n----- TOTAL EMAILS -----")
print("Total Emails:", len(df))

print("\n----- MISSING VALUES -----")
print(df.isnull().sum())

print("\nTotal Missing Values:", df.isnull().sum().sum())

print("\n----- DUPLICATE RECORDS -----")
print("Duplicate Records:", df.duplicated().sum())

print("\n----- DATA TYPES -----")
print(df.dtypes)


# ==========================================
# 4. SPAM VS HAM ANALYSIS
# ==========================================

print("\n----- EMAIL DISTRIBUTION -----")

email_counts = df["label"].value_counts()

print(email_counts)

spam_count = (df["label"] == "spam").sum()
ham_count = (df["label"] == "ham").sum()

total_emails = len(df)

print("\n----- EMAIL COUNTS -----")
print("Total Spam Emails:", spam_count)
print("Total Ham Emails:", ham_count)


# ==========================================
# 5. PERCENTAGE ANALYSIS
# ==========================================

spam_percentage = (spam_count / total_emails) * 100
ham_percentage = (ham_count / total_emails) * 100

print("\n----- EMAIL PERCENTAGES -----")

print("Spam Percentage:", round(spam_percentage, 2), "%")
print("Ham Percentage:", round(ham_percentage, 2), "%")


# ==========================================
# 6. DATASET BALANCE CHECK
# ==========================================

print("\n----- DATASET BALANCE -----")

difference = abs(spam_percentage - ham_percentage)

if difference <= 10:
    print("Dataset Status: Approximately Balanced")
else:
    print("Dataset Status: Imbalanced")

print("Difference between percentages:", round(difference, 2), "%")


# ==========================================
# 7. FINAL SUMMARY
# ==========================================

print("\n========== ANALYSIS SUMMARY ==========")

print("Total Emails:", total_emails)
print("Spam Emails:", spam_count)
print("Ham Emails:", ham_count)
print("Missing Values:", df.isnull().sum().sum())
print("Duplicate Records:", df.duplicated().sum())

print("\n========== ANALYSIS COMPLETED ==========")