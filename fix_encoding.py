import pandas as pd

# Step 1: read your wrongly-encoded CSV
df = pd.read_csv("hindi_fake_news_dataset.csv", encoding="latin1")

# Step 2: re-save with correct UTF-8 encoding
df.to_csv("hindi_fake_news_dataset_utf8.csv", index=False, encoding="utf-8")

print("✅ Re-saved correctly as hindi_fake_news_dataset_utf8.csv")

# Optional check: show few rows in Hindi
print(df.sample(5)['text'].tolist())
