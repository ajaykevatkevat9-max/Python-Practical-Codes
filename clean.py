import pandas as pd

df = pd.DataFrame({
    "user": ["Aman", "Riya", "Aman", "Kabir"],
    "text": [" AWS is GREAT! ", "Good cloud session", " AWS is GREAT! ", None]
})

df = df.drop_duplicates()
df["text"] = df["text"].fillna("").str.strip().str.lower()
print(df)
