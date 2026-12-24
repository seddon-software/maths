"""AQA GCSE quiz: negative multiplication, squares, cubes and roots (integers only)."""
import random

SUP = {2: "²", 3: "³"}


def show(n):
    """Write negative numbers with a true minus sign, in brackets."""
    return f"(−{-n})" if n < 0 else str(n)


def multiplication_pool():
    values = [n for n in range(-12, 13) if abs(n) >= 2]
    return [(f"{show(a)} × {show(b)}", a * b)
            for a in values for b in values if a < 0 or b < 0]


def power_pool():
    pool = [(f"{show(n)}²", n ** 2) for n in range(-10, 11) if abs(n) >= 2]
    pool += [(f"{show(n)}³", n ** 3) for n in range(-5, 6) if abs(n) >= 2]
    return pool


def root_pools():
    squares = [(f"√{r * r}", r) for r in range(2, 10)]
    cubes = [(f"∛{r ** 3}".replace("-", "−"), r) for r in (-4, -3, -2, 2, 3, 4)]
    return squares, cubes


def make_quiz():
    squares, cubes = root_pools()
    questions = (random.sample(multiplication_pool(), 8)
                 + random.sample(power_pool(), 6)
                 + random.sample(squares, 3)
                 + random.sample(cubes, 3))
    random.shuffle(questions)
    return questions


def get_answer():
    """Keep asking until a whole number is typed."""
    while True:
        text = input("Answer: ").strip().replace("−", "-")
        try:
            return int(text)
        except ValueError:
            print("Type a whole number, e.g. 12 or -12")


def run_quiz():
    questions = make_quiz()
    score = 0
    for number, (question, answer) in enumerate(questions, start=1):
        print(f"\nQuestion {number} of {len(questions)}:  {question}")
        if get_answer() == answer:
            score += 1
            print("Correct!")
        else:
            print(f"Not quite. The answer is {answer}")
    print(f"\nYou scored {score} out of {len(questions)}.")


def main():
    print("Negatives, Powers and Roots Quiz (press Ctrl+C to quit)")
    try:
        while True:
            run_quiz()
            if not input("\nPlay again? (y/n): ").strip().lower().startswith("y"):
                break
    except (KeyboardInterrupt, EOFError):
        print()
    print("Goodbye!")


if __name__ == "__main__":
    main()
    