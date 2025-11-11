from re import *
from collections import *


def count_word_char(text):
    words = text.split(" ")
    char = len(text)
    return len(words), char


def build_word_frequency_dict(text):
    words = findall(r"\b\w+\b", text.lower())
    word_freq = Counter(words)
    return dict(word_freq)


def top_n_frequent_words(freq_dict, n=10):
    sort_words = sorted(freq_dict.items(), key=lambda x: x[1], reverse=True)
    return sort_words[:n]


def filter_words_by_condition(freq_dict, condition_func):
    filtered_words = {
        word: freq for word, freq in freq_dict.items() if condition_func(word)
    }
    return filtered_words


user_res = input("Enter a string or stop: ")

while user_res.lower() != "stop":

    word_count, char_count = count_word_char(user_res)
    print(f"Words: {word_count}, Chars: {char_count}")

    frequency_dict = build_word_frequency_dict(user_res)

    user_quantity_top = input("Enter the number of top words: ")
    while user_quantity_top.isdigit() is False:
        user_quantity_top = input("Enter the number of top words: ")
    user_quantity_top = int(user_quantity_top)

    top_n_words = top_n_frequent_words(frequency_dict, n=user_quantity_top)
    print(f"\nTop {user_quantity_top} most frequent words ")
    for word, freq in top_n_words:
        print(f"{word}: {freq}")

    def is_longer_three(word):
        return len(word) > 3

    filtered_dict = filter_words_by_condition(frequency_dict, is_longer_three)
    print("\nFiltered words longer than three letters:")
    for word, freq in filtered_dict.items():
        print(f"{word}: {freq}")

    user_res = input("Enter a string or stop: ")

print("the program is completed")

# импортируется
#
#
#
#
#
#
#
#
#
#
