words = ("olma", "kompyuter", "kitob", "dasturlash", "python")

longest_word = words[0]
for word in words:
    if len(word) > len(longest_word):
        longest_word = word

print(longest_word)
