"""
Median Quiz - AQA GCSE Foundation
20 questions on finding and using the median.
Run with:  python median_quiz.py
"""

import random
import statistics


def fmt(x):
    """Show 8.0 as 8 and 12.35 as 12.35."""
    return f"{x:g}"


def fmt_list(nums):
    return ", ".join(fmt(n) for n in nums)


def explain_list(nums):
    s = sorted(nums)
    n = len(s)
    if n % 2 == 1:
        return (f"In order: {fmt_list(s)}.\n"
                f"There are {n} values, so the median is value number "
                f"{(n + 1) // 2}, which is {fmt(s[n // 2])}.")
    a, b = s[n // 2 - 1], s[n // 2]
    return (f"In order: {fmt_list(s)}.\n"
            f"There are {n} values, so there are two middle values, "
            f"{fmt(a)} and {fmt(b)}.\n"
            f"The median is halfway between them: ({fmt(a)} + {fmt(b)}) / 2 "
            f"= {fmt(statistics.median(s))}.")


def list_question(nums, intro="Find the median of these numbers:"):
    return {
        "prompt": f"{intro}\n    {fmt_list(nums)}",
        "answer": statistics.median(nums),
        "explanation": explain_list(nums),
    }


def freq_question(label, values, freqs):
    data = []
    for v, f in zip(values, freqs):
        data += [v] * f
    n = len(data)
    table = (f"    {label:<12}" + "".join(f"{fmt(v):>6}" for v in values) + "\n"
             f"    {'Frequency':<12}" + "".join(f"{f:>6}" for f in freqs))
    pos = (n + 1) / 2
    return {
        "prompt": f"Find the median from this frequency table:\n{table}",
        "answer": statistics.median(data),
        "explanation": (f"Total frequency = {n}, so the median is at position "
                        f"({n} + 1) / 2 = {fmt(pos)}.\n"
                        f"Count along the frequencies to that position.\n"
                        f"The median is {fmt(statistics.median(data))}."),
    }


def build_questions():
    q = []

    # Odd-sized lists (ordered, then unordered)
    q.append(list_question([3, 7, 8, 12, 15]))
    q.append(list_question([9, 2, 14, 6, 5]))
    q.append(list_question([21, 4, 17, 8, 30, 11, 2]))
    q.append(list_question([15, 3, 9, 22, 6, 18, 12, 1, 7]))

    # Even-sized lists
    q.append(list_question([4, 10, 6, 12]))
    q.append(list_question([2, 5, 5, 7, 9, 11, 20, 3]))
    q.append(list_question([14, 8, 19, 5, 11, 23]))
    q.append(list_question([31, 25, 40, 28, 36, 22, 33, 29]))

    # Negatives and decimals
    q.append(list_question([-3, 5, -8, 2, 0], "Find the median of these temperatures (degrees C):"))
    q.append(list_question([12.5, 11.8, 13.1, 12.2], "Find the median of these race times (seconds):"))

    # Position of the median
    q.append({
        "prompt": "A list has 21 numbers written in order.\nWhich position is the median? (e.g. type 5 for the 5th value)",
        "answer": 11,
        "explanation": "Position = (n + 1) / 2 = (21 + 1) / 2 = 11, so the 11th value.",
    })
    q.append({
        "prompt": "A list has 40 numbers written in order.\nThe median is halfway between two values. Which position is it at?\n(Use (n + 1) / 2 and give a decimal, e.g. 3.5)",
        "answer": 20.5,
        "explanation": "Position = (40 + 1) / 2 = 20.5, so halfway between the 20th and 21st values.",
    })

    # Frequency tables
    q.append(freq_question("Pets", [0, 1, 2, 3], [2, 4, 3, 2]))
    q.append(freq_question("Shoe size", [4, 5, 6, 7], [3, 6, 8, 3]))
    q.append(freq_question("Goals", [0, 1, 2, 3, 4], [5, 7, 4, 3, 1]))

    # Missing value questions
    q.append({
        "prompt": "Five numbers in order are:\n    3, 5, x, 9, 12\nThe median is 8. What is x?",
        "answer": 8,
        "explanation": "With 5 values the median is the 3rd value. The 3rd value is x, so x = 8.",
    })
    q.append({
        "prompt": "Four of five numbers are 2, 5, 9 and 12.\nThe median of all five numbers is 7. What is the fifth number?",
        "answer": 7,
        "explanation": "With 5 values the median is the middle one. 2 and 5 are below 7 and 9 and 12 are above, so the fifth number must be 7.",
    })

    # Applied / comparing
    q.append(list_question([120, 95, 150, 110, 135, 100, 125],
                           "Seven houses sold for these prices (in thousands of pounds). Find the median price:"))
    ages = [34, 28, 45, 52, 39, 41]
    q.append(list_question(ages, "Six teachers have these ages. Find the median age:"))
    a = [6, 9, 4, 11, 8]
    b = [10, 15, 12, 18, 13]
    diff = statistics.median(b) - statistics.median(a)
    q.append({
        "prompt": ("Group A scores: " + fmt_list(a) + "\n"
                   "    Group B scores: " + fmt_list(b) + "\n"
                   "    How much bigger is the median of Group B than the median of Group A?"),
        "answer": diff,
        "explanation": (f"Median of A = {fmt(statistics.median(a))}, "
                        f"median of B = {fmt(statistics.median(b))}.\n"
                        f"Difference = {fmt(statistics.median(b))} - {fmt(statistics.median(a))} = {fmt(diff)}."),
    })

    return q


def ask(question, number, total):
    print(f"\nQuestion {number} of {total}")
    print(f"  {question['prompt']}")
    for attempt in (1, 2):
        raw = input("  Your answer: ").strip()
        try:
            guess = float(raw)
        except ValueError:
            print("  Please type a number.")
            continue
        if abs(guess - question["answer"]) < 1e-9:
            print("  Correct!" if attempt == 1 else "  Correct on your second go!")
            return 2 if attempt == 1 else 1
        if attempt == 1:
            print("  Not quite. Have another go (remember to put the numbers in order first).")
    print("  The answer was " + fmt(question["answer"]) + ".")
    for line in question["explanation"].split("\n"):
        print("  " + line)
    return 0


def main():
    print("=" * 50)
    print("  MEDIAN QUIZ  -  AQA GCSE Foundation")
    print("=" * 50)
    print("20 questions. 2 points for a correct answer first time,")
    print("1 point if you get it on your second try.")

    questions = build_questions()
    random.shuffle(questions)
    score = 0
    for i, question in enumerate(questions, start=1):
        score += ask(question, i, len(questions))

    total = len(questions) * 2
    print("\n" + "=" * 50)
    print(f"  Final score: {score} / {total}")
    pct = score / total * 100
    if pct >= 85:
        print("  Excellent - you really know your medians!")
    elif pct >= 60:
        print("  Good work. Review the ones you missed and try again.")
    else:
        print("  Keep practising: order the numbers first, then find the middle.")
    print("=" * 50)


if __name__ == "__main__":
    main()