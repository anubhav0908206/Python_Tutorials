#Given a paragraph of text, describe (with pseudocode) how you would use dictionaries and sets to count unique word frequencies, and explain how this logic could be encapsulated inside a reusable function with default parameters.

def word_frequency(text, separator=" "):
    words = text.lower().split(separator)
    frequency = {}

    unique_words = set()

    for word in words:
        word = word.strip(".,!?;:")

        if word == "":
            continue

        unique_words.add(word)

        if word in frequency:
            frequency[word] += 1
        else:
            frequency[word] = 1

    return frequency, unique_words

text = input("Enter a paragraph: ")

frequency, unique_words = word_frequency(text)

print("\nWord Frequencies:")
for word, count in frequency.items():
    print(word, ":", count)

print("\nUnique Words:")
print(unique_words)

print("\nTotal Unique Words:", len(unique_words))