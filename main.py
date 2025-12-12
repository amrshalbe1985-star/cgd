import random
import time
import string

def random_joke():
    jokes = [
        "Why did the computer go to the doctor? It had a virus! 😂",
        "Why don’t programmers like nature? Too many bugs! 🤣",
        "I tried to catch some fog yesterday… I mist. 😅",
        "Why was the math book sad? It had too many problems!"
    ]
    return random.choice(jokes)

def random_quote():
    quotes = [
        "Success is not final; failure is not fatal.",
        "Dream big. Work hard. Stay focused.",
        "Every day is a new opportunity.",
        "Believe you can and you're halfway there."
    ]
    return random.choice(quotes)

def analyze_text(text):
    words = text.split()
    return {
        "characters": len(text),
        "words": len(words),
        "unique_words": len(set(words))
    }

def generate_password(length=12):
    characters = string.ascii_letters + string.digits + "!@#$%^&*()"
    return ''.join(random.choice(characters) for _ in range(length))

def ascii_art():
    arts = [
        r"""
 /\_/\  
( o.o ) 
 > ^ <  
""",
        r"""
(•◡•) /
/︶\  
""",
        r"""
[=== Robot ===]
   0    0
    ∆∆∆
  \_____/
"""
    ]
    return random.choice(arts)

def guess_game():
    number = random.randint(1, 20)
    print("I picked a number between 1 and 20. Try to guess it!")
    while True:
        guess = int(input("Your guess: "))
        if guess == number:
            print("🎉 Correct! You win!")
            break
        elif guess < number:
            print("Higher!")
        else:
            print("Lower!")

def countdown(seconds):
    print(f"Timer started for {seconds} seconds...")
    time.sleep(seconds)
    print("⏰ Time's up!")

def menu():
    while True:
        print("""
=============================
   Python Fun Tool (English)
=============================
1) Random joke
2) Random quote
3) Text analyzer
4) Password generator
5) ASCII art
6) Guess-the-number game
7) Countdown timer
0) Exit
=============================
""")

        choice = input("Choose an option: ")

        if choice == "1":
            print(random_joke())

        elif choice == "2":
            print(random_quote())

        elif choice == "3":
            text = input("Enter your text: ")
            print(analyze_text(text))

        elif choice == "4":
            length = input("Password length (default 12): ")
            length = int(length) if length else 12
            print("Generated password:", generate_password(length))

        elif choice == "5":
            print(ascii_art())

        elif choice == "6":
            guess_game()

        elif choice == "7":
            sec = int(input("Seconds: "))
            countdown(sec)

        elif choice == "0":
            print("Goodbye!")
            break

        else:
            print("Invalid choice, try again.")

if __name__ == "__main__":
    menu()
