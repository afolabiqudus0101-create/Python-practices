from collections import Counter

with open("sample. txt", "r",
encoding="utf-8") as f:
    text = f.read().lower()

words = [w.strip(",,!?;:\"'()[]") for w in
text.split()]
counts = Counter(words)

for word, cnt in counts.most_common(10):
    print(word, cnt)