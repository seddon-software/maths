
import random
import os

QUESTIONS = 20

# Rounding name, description, rounding function


ROUNDING = [
    ("nearest 10", "nearest 10",
     lambda x: round(x, -1)),

    ("nearest 100", "nearest 100",
     lambda x: round(x, -2)),

    ("nearest 1000", "nearest 1000",
     lambda x: round(x, -3)),

    ("1 decimal place", "1 decimal place",
     lambda x: round(x, 1)),

    ("2 decimal places", "2 decimal places",
     lambda x: round(x, 2)),

    ("3 decimal places", "3 decimal places",
     lambda x: round(x, 3)),

    ("1 significant figure", "1 significant figure",
     lambda x: round_sig(x, 1)),

    ("2 significant figures", "2 significant figures",
     lambda x: round_sig(x, 2)),

    ("3 significant figures", "3 significant figures",
     lambda x: round_sig(x, 3)),
]


def clear_screen():
    os.system("clear")


def round_sig(x, sig):
    if x == 0:
        return 0

    return round(x, sig - int(
        __import__("math").floor(
            __import__("math").log10(abs(x))
        )
    ) - 1)


def generate_question(count):

    name, description, rounding = random.choice(ROUNDING)

    # Generate starting value
    if "significant figure" in name:
        value = random.uniform(0.001, 99999)
        value = round(value, 5)

    elif "decimal place" in name:
        value = random.uniform(-100, 100)
        value = round(value, 4)

    else:
        value = random.randint(1, 99999)

    answer = rounding(value)

    question = (
        f"{count}: Round {value} to the {description}"
    )

    return question, answer, description


def quiz():

    correct = 0
    total = 0

    clear_screen()

    print("ROUNDING NUMBERS QUIZ")
    print("--------------------")
    print(f"{QUESTIONS} questions")
    print("Enter your answer in the required form.")
    print("Type 'q' to exit.\n")

    input("Press ENTER to start...")

    for count in range(1, QUESTIONS + 1):

        clear_screen()

        question, answer, description = (
            generate_question(count)
        )

        print("ROUNDING NUMBERS QUIZ")
        print("--------------------\n")

        print(f"\033[91m{question}\033[0m")

        user_input = input("\nYour answer: ").strip()

        if user_input.lower() == "q":
            break

        try:
            user_answer = float(user_input)

        except ValueError:
            print("\nPlease enter a valid number.")
            input("\nPress ENTER to continue...")
            continue

        total += 1

        if user_answer == answer:
            print("\nCorrect!")
            correct += 1

        else:
            print(f"\nWrong! Answer = {answer}")

        input("\nPress ENTER for next question...")

    clear_screen()

    print("FINAL RESULTS")
    print("-------------")

    print(f"Questions answered: {total}")
    print(f"Correct: {correct}")

    if total > 0:
        accuracy = correct / total * 100
        print(f"Accuracy: {accuracy:.1f}%")
    else:
        print("No questions answered.")

    print("\nQuiz finished!")


if __name__ == "__main__":
    quiz()
