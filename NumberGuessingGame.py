import random
ug = 0
secret = random.randint(1,50)
lives = 5

while secret != ug or lives > 0:
    ug = int(input("Enter your number guess."))
    if ug == secret:
        print("You won with",lives,"lives! The number was",secret,"!")
    else:
        lives -= 1
        print("You have",lives,"lives remaining.")
        if lives == 0:
            print("You lose! The secret number was",secret,".")
            break
        else:
            if abs(secret - ug) <= 5:
                print("You are hot!🔥")

            elif abs(secret - ug) <= 10:
                print("You are warm!🌡️")

            elif abs(secret - ug) <= 15:
                print("You are cold!🥶")

            else:
                print("You are ice cold.🧊")
