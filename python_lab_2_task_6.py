from random import *


def correct_bet(user_bet, balance):
    if user_bet.isdigit() is False:
        return False
    user_bet = int(user_bet)
    if 0 < user_bet <= balance:
        return True
    else:
        return False


def roll():
    return randint(2, 12)


def play_round(bet):
    user_roll = roll()
    cpu_roll = roll()
    action_balance = 0

    if user_roll > cpu_roll:
        action_balance = 1
    elif user_roll < cpu_roll:
        action_balance = -1
    elif user_roll == cpu_roll:
        action_balance = 0

    return user_roll, cpu_roll, action_balance


def bet_strategy(balance, round_idx):
    user_bet = input("Place a bet: ")

    while correct_bet(user_bet, balance) is False:
        print("Uncorrect bet")
        user_bet = input("Place a bet: ")

    user_bet = int(user_bet)

    user_roll, cpu_roll, action_balance = play_round(user_bet)

    if action_balance == 1:
        balance += user_bet
        print(
            f"R{round_idx}: you = {user_roll}, cpu = {cpu_roll} => +{user_bet}, balance = {balance}"
        )
    elif action_balance == -1:
        balance -= user_bet
        print(
            f"R{round_idx}: you = {user_roll}, cpu = {cpu_roll} => -{user_bet}, balance = {balance}"
        )
    elif action_balance == 0:
        print(
            f"R{round_idx}: you = {user_roll}, cpu = {cpu_roll} => 0 * {user_bet}, balance = {balance}"
        )

    return balance


def run_game(rounds):
    balance = 800
    while True:
        balance = bet_strategy(balance, rounds)
        if balance <= 0:
            break
        elif balance > 1500:
            break
        rounds += 1
    if balance <= 0:
        return -1
    else:
        return 1


flag = 0
while flag == 0:
    flag = run_game(rounds=1)

if flag == -1:
    print("You lose")
else:
    print("You win")
