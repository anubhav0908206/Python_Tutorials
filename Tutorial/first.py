#Trace the output of a short python program that uses nested if-elif-else statements combined with a for loop and a break/continue statement; justify the type casting used for user input.

n = int(input("Enter a number: "))

for i in range(1, 11):

    if i == 3:
        continue

    result = n * i

    if result > 50:
        if result % 2 == 0:
            print(result, "is greater than 50 and even")
        elif result % 2 != 0:
            print(result, "is greater than 50 and odd")
        else:
            print("Invalid result")
        break

    elif result == 50:
        print(result, "is equal to 50")

    else:
        print(result, "is less than 50")