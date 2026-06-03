from rich.console import Console
import time
import random

console = Console()
user_number=0

attempts=0


def typewriter(text, delay=0.01):
    for char in text:
        console.print(char, end='', soft_wrap=True, highlight=False)
        time.sleep(delay)
    console.print()
typewriter("Hello!")
typewriter("I have a special game for you today!")
typewriter("This game is about guessing the secret number!")
typewriter("I will choose a number through 1-100 and you will guess it!")
secret_number=random.randint(1, 100)
while secret_number != user_number:
    user_number=int(input("Enter your number here: "))
    if secret_number>user_number:
        typewriter("Secret number is greater than your number!")
    elif secret_number<user_number:
        typewriter("Secret number is less then your number!")
    else:
        typewriter("you guessed my secret number!")
        typewriter("Congratulations")

    attempts+=1

typewriter("You have guessed: "+str(attempts)+" times")