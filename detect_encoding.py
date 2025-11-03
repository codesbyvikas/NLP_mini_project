# import chardet

file_path = "Dataset/Hindi_fake_news\Hindi_fake_news (1).txt"   # pick any one of your source text files

with open("Dataset/Hindi_fake_news\Hindi_fake_news (1).txt", "r", encoding="utf-8") as f:
    for i in range(5):
        print(f.readline().strip())

