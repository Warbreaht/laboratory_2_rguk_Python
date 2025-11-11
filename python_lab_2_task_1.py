def process_words(words):
    lower_word = map(lambda word: word.lower(), words)
    filter_words = filter(lambda word: len(word) > 3, lower_word)
    sorted_words = sorted(filter_words)
    return sorted_words


user_words = input("Enter a string of words separated by a space: ")
words_list = user_words.split(" ")
print(process_words(words_list))

# 1. принимает строку.
# 2. создает список слов
# 3. функция принимает список слов.
#  lower_word создает с помошь новый список слов с нижним регистором
#  filter_words еще один список слов больше 3
#  sorted_words сортирует список и возращает список
