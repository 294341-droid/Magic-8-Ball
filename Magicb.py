import random 

responses = [
    "Yes!",
    "It is certain",
    "It is decidedly so",
    "Without a doubt",
    "Yes definitely",
    "You may rely on it",
    "As I see it, yes",
    "Most likely",
    "Outlook good",
    "Yes",
    "Signs point to yes",
    "Reply hazy, try again",
    "Ask again later",
    "Better not tell you now",
    "Cannot predict now",
    "Concentrate and ask again",
    "Don't count on it",
    "My reply is no",
    "My sources say no",
    "Outlook not so good",
    "Very doubtful",
    "Sure why not",
    "I think you need more sleep",
    "You should go to therapy",
    "Have a good day",
    "Good night"
]

print("Welcome to Allison's Magic 8 Ball!")
print()

while True:
    question = input('Ask a question or type "n" to quit: ')
    if question == 'n':
        print("Thank you for using the Magic 8 Ball!")
        break
    else: 
        answer = random.choice(responses)
        print(f"Magic 8 Ball: {answer}\n")
