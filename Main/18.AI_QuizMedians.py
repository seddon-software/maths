
import os, time, random

while True:

    count = random.randint(5, 11)
    numbers = [random.randint(5, 99) for _ in range(count)]

    s = sorted(numbers)
    if count % 2 == 1:
        median = s[count // 2]
    else:
        median = (s[count // 2 - 1] + s[count // 2]) / 2

    print("\nFind the median of:")
    print(numbers)

    while True:
        answer = input("Median ?: ").strip()

        if answer == "":
            print(f"{sorted(numbers)}, {len(numbers)}")
            continue

        if float(answer) == median:
            print("Correct!")
        else:
            print(f"Incorrect. The median is {median}.")

        break
    time.sleep(5)
    os.system("clear")
