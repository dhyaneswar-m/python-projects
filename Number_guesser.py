import random

secret = random.randint(1, 100)
attempt = 0
won = False

print("I am thinking of a number between 1 and 100")
print("You have 5 attempts")

while attempt < 5:
    guess = int(input("Guess the number: "))
    attempt += 1

    if guess == secret:
        print(f"Correct! You took {attempt} attempts")
        won = True
        break
    elif guess < secret:
        print("The number is bigger than your guess")
    else:
        print("The number is smaller than your guess")

    print(f"Attempts left: {5 - attempt}")

if not won:
    print("""
 ██████╗  █████╗ ███╗   ███╗███████╗
██╔════╝ ██╔══██╗████╗ ████║██╔════╝
██║  ███╗███████║██╔████╔██║█████╗
██║   ██║██╔══██║██║╚██╔╝██║██╔══╝
╚██████╔╝██║  ██║██║ ╚═╝ ██║███████╗
 ╚═════╝ ╚═╝  ╚═╝╚═╝     ╚═╝╚══════╝

 ██████╗ ██╗   ██╗███████╗██████╗
██╔═══██╗██║   ██║██╔════╝██╔══██╗
██║   ██║██║   ██║█████╗  ██████╔╝
██║   ██║╚██╗ ██╔╝██╔══╝  ██╔══██╗
╚██████╔╝ ╚████╔╝ ███████╗██║  ██║
 ╚═════╝   ╚═══╝  ╚══════╝╚═╝  ╚═╝
""")
    print(f"The number was {secret}")
