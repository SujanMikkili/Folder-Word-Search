import os
from threading import Thread, Lock
import pandas as pd
path = input("Enter folder path: ")
word = input("Enter search word: ")
lock = Lock()
def search_word(full_path):
    try:
        if full_path.endswith(".txt"):
            with open(full_path, "r") as f:
                data = f.read()
            count = data.lower().count(word.lower())
            with lock:
                print(f"{full_path} --> '{word}' count = {count}")
        elif full_path.endswith(".xlsx"):
            df = pd.read_excel(full_path)
            data = df.astype(str).to_string()
            count = data.lower().count(word.lower())
            with lock:
                print(f"{full_path} --> '{word}' count = {count}")
    except Exception as e:
        with print_lock:
            print(f"\nCannot read: {full_path}")
threads = []
for root, folders, files in os.walk(path):
    for file in files:
        full_path = os.path.join(root, file)
        t = Thread(target=search_word, args=(full_path,))
        threads.append(t)
        t.start()
for t in threads:
    t.join()
