import random
import time
# ========================= welcome ======================
def welcome():
    print("********************* Welcome to the Number Guessing Game! *********\n\
---> I'm thinking of a number between 1 and 100.\n")
    print("Please select the difficulty level:\n\
        1. Easy (10 chances)\n\
        2. Medium (5 chances)\n\
        3. Hard (3 chances)")
    return not_valid_diff()

# ====================== Handle entering invalid number =============
def not_valid_diff():
    diff = None
    while type(diff) is not int :
        try:
            diff = int(input("Enter your choice:"))
        except ValueError:
            print("Invalid input.Please enter a number.")
    return level(diff)


def not_valid_guess():
    while True:
        try:
            guessed = int(input("Enter your guess (0-100): "))

            if 0 <= guessed <= 100:
                return guessed
            else:
                print("Out of range! Must be 0 to 100.")

        except ValueError:
            print("Invalid input. Please enter a number.")


# ====================== choose difficuility ====================
def level(lvl):
    if lvl == 1:
        print("Great! You have selected the Easy difficulty level.")
        print("Let's start the game!")
        return 10
    elif lvl == 2:
        print("Great! You have selected the Medium difficulty level.")
        print("Let's start the game!")
        return 5
    elif lvl == 3:
        print("Great! You have selected the Hard difficulty level.")
        print("Let's start the game!")
        return 3
    else:
        print("incorrect choice!\nPlease Enter 1, 2 or 3")
        # print("Enter your choice again:")
        return not_valid_diff()

# ========================== check the guess ============================
def chk():
    attempts = chances
    correct = False
    num = random.randint(1, 100)
    print(num)
    begin = time.time()
    while attempts > 0:
        guessed_num = not_valid_guess()
        if guessed_num == num:
            attempts -= 1
            end = time.time()
            print(f"Congratulations! You guessed the correct number in {chances-attempts} attempts.")
            print(f"Elapsed time: {end - begin:.2f} seconds\n")
            break
        elif guessed_num < num:
            attempts -= 1
            print(f"Incorrect! The number is greater than {guessed_num}.")
            print(f"You still have {attempts} chances")
        else:
            attempts -= 1
            correct = True
            print(f"Incorrect! The number is less than {guessed_num}.")
            print(f"You still have {attempts} chances")

    if attempts == 0 and not correct:
        print(f"the number was {num} :)")
    more_quit = input("1-press 1 to keep playing\n2-press any key to quit the game\n\
Your Answer:")
    if more_quit == '1':
        start()
    else:
        print("Thanks for playing<3! Goodbye!")

# ====================== @ start of the game =======================
def start():
    global chances
    chances = welcome()
    chk()

start()
