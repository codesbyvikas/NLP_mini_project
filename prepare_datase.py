import os
import re
import pandas as pd
from tqdm import tqdm


FAKE_DIR = "Dataset/Hindi_fake_news" 
REAL_DIR = "Dataset/Hindi_real_news"  
OUTPUT_CSV = "hindi_fake_news_dataset.csv"


def clean_hindi_text(text: str) -> str:
    """Remove URLs, punctuation, English words, and normalize Hindi text."""
    text = re.sub(r"http\S+|www\S+", "", text)
    text = re.sub(r"[^ऀ-ॿ\s]", " ", text) 
    text = re.sub(r"\s+", " ", text).strip()
    return text

#Read Files
def load_file_lines(file_path: str, label: int):
    """Reads a file line-by-line and returns cleaned text with label."""
    data = []
    with open(file_path, "r", encoding="utf-8") as f:
        for line in f:
            text = line.strip()
            if len(text) > 30: 
                text = clean_hindi_text(text)
                data.append((text, label))
    return data

#Load files
def load_all_from_folder(folder_path: str, label: int):
    """Loads all .txt files in a folder with the given label."""
    dataset = []
    txt_files = [os.path.join(folder_path, f) for f in os.listdir(folder_path) if f.endswith(".txt")]

    print(f"\n📂 Found {len(txt_files)} files in '{folder_path}'")
    for file_path in tqdm(txt_files, desc=f"Loading from {os.path.basename(folder_path)}"):
        dataset.extend(load_file_lines(file_path, label))
    
    return dataset


if __name__ == "__main__":
    fake_data = load_all_from_folder(FAKE_DIR, 0)
    real_data = load_all_from_folder(REAL_DIR, 1)

    # Combine into one DataFrame
    df = pd.DataFrame(fake_data + real_data, columns=["text", "label"])
    print(f"\n✅ Loaded total {len(df)} news articles.")

    # Drop duplicates or invalid entries
    df = df.drop_duplicates(subset=["text"])
    df = df[df["text"].str.len() > 30]

    # Shuffle data
    df = df.sample(frac=1, random_state=42).reset_index(drop=True)

    # Save to CSV
    df.to_csv(OUTPUT_CSV, index=False, encoding="utf-8")
    print(f"\n💾 Dataset saved successfully to: {OUTPUT_CSV}")
    print(df.head(5))
