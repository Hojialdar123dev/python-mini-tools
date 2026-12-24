"""Matndagi so‘zlar soni va eng ko‘p uchragan so‘zni topadi."""

import re
from collections import Counter


def analyze(text):
    text = re.sub("[‘’ʻʼ`]", "'", text.casefold())
    words = re.findall(r"[^\W\d_]+(?:'[^\W\d_]+)*'?", text)
    if not words:
        return 0, "", 0
    word, count = Counter(words).most_common(1)[0]
    return len(words), word, count


if __name__ == "__main__":
    total, word, count = analyze(input("Matn kiriting: "))
    print(f"So‘zlar soni: {total}")
    if total:
        print(f"Eng ko‘p uchragan so‘z: {word} ({count} marta)")
