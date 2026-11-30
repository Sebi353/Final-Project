"""Lunch menu and secret agent experiment program.

Waiter asks and states the menu; the customer enters 0 for none
or any whole number for a quantity. Used at the end of the flow.
"""

__author__ = "Sebastian Oliva Tan"

import sys


def goodbye():
    print("Goodbye!")
    sys.exit()


def valid_int(prompt):
    """Prompt until the user enters a valid integer."""
    valid = False
    value = 0

    while not valid:
        try:
            value = int(input(prompt))
            valid = True
        except ValueError:
            print("Please enter a whole number and try again.")

    return value


def valid_word(prompt, target_word):
    """Prompt until the user enters target_word (case-insensitive)."""
    valid = False
    word = ""
    expected = target_word.strip().lower()

    while not valid:
        word = input(prompt).strip().lower()
        if word == expected:
            valid = True
        else:
            print("Please enter the correct word and try again.")

    return word


if __name__ == '__main__':
    print(
        "Lunch Menu"
    )
    print(
        "Answer only using numbers, 0 for no or nothing and any number for"
        " yes and how many items you want."
    )
    burger = valid_int(
        "How many burgers would you like? They are $11 dollars: "
    )
    if burger > 4:
        print(
            "Are you sure? Anything greater than 4 burgers will be bad for "
            "you, as you wish."
        )
    else:
        print(
            "Good choice, keeping it the first item on the menu light."
        )
    burger_cost = float(
        11.00
    )
    fries = valid_int(
        "Any fries? They are $6 dollars per serving: "
    )
    fries_cost = float(
        6.00
    )
    soda = valid_int(
        "Soda drinks are $2 dollars each, how many would you like?: "
    )
    soda_cost = float(
        2.00
    )
    if soda > 0:
        refills = valid_int(
            "Refills of the drinks are $0.50, how many would you like?: "
        )
    refills_cost = float(
        0.50
    )
    print(
        "We also have appetizers, for now only mozzarella sticks "
    )
    appetizers = valid_int(
        "They are $7 dollars each serving: "
    )
    appetizers_cost = float(
        7.00
    )
    cheeseburger = valid_int(
        "We also have cheese burgers for $12 dollars: "
    )
    cheeseburger_cost = float(
        12.00
    )
    if soda > 0:
        print(
            "Your total is: $",
            format(
                burger_cost * burger + fries * fries_cost + soda * soda_cost +
                refills * refills_cost + appetizers * appetizers_cost +
                cheeseburger * cheeseburger_cost,
                "2.2f"
            ),
            sep='')
    else:
        print(
            "Your total is: $",
            format(
                burger_cost * burger + fries * fries_cost + soda * soda_cost +
                appetizers * appetizers_cost + cheeseburger *
                cheeseburger_cost,
                "2.2f"
            ),
            sep='')

    # Waiter is a secret agent for an experiment in order to shamelessly
    # add onto the project
    print(
        "Now I will ask a series of questions you may refuse of course with "
        "a no or you may accept with a yes: "
    )
    word_1 = "no"
    word_2 = "yes"
    experiment = input('').strip().lower()
    print(
        "Now I will ask a series of questions you may refuse of course with "
        "a no or you may accept with a yes: "
    )
    word_1 = "no"
    word_2 = "yes"
    experiment = input("").strip().lower()
    while experiment not in (word_1, word_2):
        print("Please enter 'yes' or 'no' and try again.")
        experiment = input("").strip().lower()
    if experiment == word_1:
        goodbye()
    elif experiment == word_2:
        print("Question 1: What is 2**2: ")
        answer_1 = valid_int("")
        if answer_1 == 4:
            print("Correct!")
        else:
            print("Wrong!")
    print(
        "Second question, what is 4*3? "
    )
    answer_2 = valid_int('')
    if answer_2 == 12:
        print(
            'Correct!'
        )
    else:
        print(
            'Wrong!'
        )
    print(
        "Third question, this time you may answer many times until you get it"
        "right. What is 9%2 "
    )
    answer_3 = valid_int('')
    while answer_3 != 1:
        answer_3 = valid_int('')
    else:
        print(
            'Correct!'
        )
        print(
            "Fourth question, type any word of your choice four times: "
        )
    for i in range(4):
        answer_4 = input('')
    print(
        "Fifth question, what is 2*2 or what is 2+3? But only answer one: "
    )
    answer_5 = valid_int('')
    if answer_5 == 4 or answer_5 == 5:
        print(
            'Correct!'
        )
    else:
        print(
            'Wrong!'
        )
    print("6th question, you will count down from 5: ")
    countdown = 5
    while countdown > 0:
        answer_6 = input('')
        countdown -= 1

    goodbye()
