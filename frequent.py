import re


def top_words(text, limit=3):
    words = re.findall(r"[a-z]+", text.lower())
    counts = {}

    for word in words:
        counts[word] = counts.get(word, 0) + 1

    ranked_words = sorted(
        counts.items(),
        key=lambda item: (-item[1], item[0])
    )
    return ranked_words[:limit]


text = input("Enter a sentence: ")
results = top_words(text)

if results:
    for word, count in results:
        print(f"{word}: {count}")
else:
    print("No words found.")