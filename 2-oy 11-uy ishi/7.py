words = ("kitob", "maktab", "dasturlash", "kompyuter")

vowels = []
for word in words:
    for letter in word:
        if letter.lower() in "aeiou":
            vowels.append(letter)

print(vowels)
