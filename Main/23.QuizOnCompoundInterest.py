import random
import os

QUESTIONS = 20

def clear_screen():
    os.system("clear")

def get_answer():
    while True:
        answer = input("Your answer (£): ").strip()
        answer = answer.replace("£", "").replace(",", "")

        try:
            return round(float(answer), 2)
        except ValueError:
            print("Please enter a valid amount.")

def compound_interest(principal, rate, years):
    return principal * (1 + rate / 100) ** years

def main():
    score = 0

    clear_screen()
    print("COMPOUND INTEREST QUIZ")
    print()
    print("Calculate the amount after compound interest.")
    print("Interest is added once each year.")
    print("Give your answer to 2 decimal places.")
    print()

    for question in range(1, QUESTIONS + 1):
        principal = random.randint(1001, 3000)
        rate = random.randint(6, 50) / 10
        years = random.choice([2, 3, 5])

        answer = round(
            compound_interest(principal, rate, years),
            2
        )

        print(f"Question {question} of {QUESTIONS}")
        print(f"Starting amount: £{principal:.2f}")
        print(f"Interest rate: {rate:.1f}% per year")
        print(f"Number of years: {years}")
        print()

        user_answer = get_answer()

        if user_answer == answer:
            print("Correct!")
            score += 1
        else:
            print(f"Incorrect. The answer is £{answer:.2f}")

        print()
        input("Press Enter for the next question...")
        clear_screen()

    print("QUIZ COMPLETE")
    print()
    print(f"You scored {score} out of {QUESTIONS}.")

    percentage = score / QUESTIONS * 100
    print(f"Percentage: {percentage:.0f}%")

if __name__ == "__main__":
    main()
    