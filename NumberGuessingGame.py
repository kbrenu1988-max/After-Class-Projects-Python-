print("===== Number Guessing Game ====")
num = 83
attempts = 0
while attempts < 5:

    guess = int(input("Enter a random number: "))
    attempts = attempts + 1

    if guess == num:
            print("You win! The secret number is ", num)
    else:

        if 78 < guess < 85:
            print("Close but not accurate")
        
        elif num != guess:
            print("Wrong! but try again")

    if attempts == 5 and guess != num:
        print("Time is over! The correct secret number is ", num)
