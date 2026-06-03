from rich.console import Console
import time
import random

console = Console()
with open("words.txt","r") as file:
    content=file.read()
    words=content.split(", ")
secret_word=random.choice(words)

attempts=0
user_letter=[]

def typewriter(text, delay=0.01):
    for char in text:
        console.print(char, end='', soft_wrap=True, highlight=False)
        time.sleep(delay)
    console.print()
typewriter("Hello!")
typewriter("I have a new special game for you!")
typewriter("It's called hangman")
typewriter("The way you play it is I have a secret word, and you try to guess it by typing 1 letter.")


while True:
    show_word=""
    letter=input("Enter your letter: ")
    user_letter.append(letter)
    print(user_letter)
    for _ in secret_word:
        if _ in user_letter:
            show_word+=_
        else:
            show_word+="*"
    print(show_word)
    attempts+=1
    if show_word==secret_word:
        typewriter("Congratulations you guessed my secret word! "+(str(attempts)+" times"))
    
        break