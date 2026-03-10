text = input("Введите текст: ")
text = text.lower()
punctuation = [".", ",", "!", "?"]

for i in punctuation:
    text = text.replace(i, " ")
words = text.split()

print(words)

words_unique_dict = {}

for item in words:
    if item in words_unique_dict:
        words_unique_dict[item] += 1
    else:
        words_unique_dict[item] = 1

unique_count = len(words_unique_dict)
print(unique_count)
letters = text
letters_unique_dict = {}
for z in letters:
    if z in letters_unique_dict:
        letters_unique_dict[z] += 1
    else:
        letters_unique_dict[z] = 1

letters_count = len(letters_unique_dict)
print(letters_count)
