from random import *


def make_password_generation(lenght):
    dictionary_set = (
        "0 1 2 3 4 5 6 7 8 9"
        + "q a z x s w e d c v f r t g b n h y u j m k i o l p"
        + "q a z x s w e d c v f r t g b n h y u j m k i o l p".upper()
    ).split(" ")

    password = ""

    gen_password = choices(dictionary_set, k=lenght)
    for i in gen_password:
        password += i

    return password


user_res = input("Enter the password length: ")
while user_res.isdigit() is False:
    user_res = input("Enter the password length: ")
user_res = int(user_res)

while user_res != 0:
    gen = make_password_generation(user_res)
    print(gen)

    user_res = input("enter the password length or 0 to stop the program: ")
    while user_res.isdigit() is False:
        user_res = input("enter the password length or 0 to stop the program: ")
    user_res = int(user_res)

print("the program is completed")
