
import random

print("Which level do you want? Enter a number:")
print("1 - simple operations with numbers 2-9")
print("2 - integral squares of 11-29")

while True:
    try:
        level = int(input("> "))
        if level == 1 or level == 2:
            break
        else:
            print("Incorrect format.")
    except ValueError:
        print("Incorrect format.")

correct_answers = 0

for i in range(5):
    if level == 1:
        num1 = random.randint(2, 9)
        num2 = random.randint(2, 9)
        operation = random.choice(["+", "-", "*"])

        print(num1, operation, num2)

        if operation == "+":
            correct_answer = num1 + num2
        elif operation == "-":
            correct_answer = num1 - num2
        else:
            correct_answer = num1 * num2

    else:
        num1 = random.randint(11, 29)
        print(num1)
        correct_answer = num1 ** 2

    while True:
        try:
            answer = int(input("> "))
            break
        except ValueError:
            print("Incorrect format.")

    if answer == correct_answer:
        print("Right!")
        correct_answers += 1
    else:
        print("Wrong!")

print("Your mark is", str(correct_answers) + "/5.")

print("Would you like to save your result to the file?")
print("Enter yes or no.")

save_result = input("> ")

if save_result.lower() in ["yes", "y"]:
    name = input("What is your name?\n> ")

    if level == 1:
        level_description = "simple operations with numbers 2-9"
    else:
        level_description = "integral squares of 11-29"

    with open("results.txt", "a", encoding="utf-8") as file:
        file.write(
            f"{name}: {correct_answers}/5 in level {level} "
            f"({level_description}).\n"
        )

    print('The results are saved in "results.txt".')
