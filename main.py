import random

LINES = [
    "I'm away. The cat is running the house. It has not decided to answer you.",
    "Your email was received, sat on, and ignored. The cat thanks you.",
    "Out of office. I'm on vacation. The cat is judging your inbox.",
    "The owner is away. The cat will reply after its nap. There are many naps.",
    "Your message was filed under 'things that can wait'. The cat filed it. It is a cat.",
    "I'm out. The cat is in. It will not reply. It will stare through the screen.",
    "Thank you for your email. The cat read it. The cat did not care.",
    "Away from keyboard. The cat is on the keyboard. It sends its regards.",
    "Your request reached the cat. The cat is considering ignoring it.",
    "Out of office until further notice. The cat has further notice. It won't tell you.",
]

if __name__ == "__main__":
    print(random.choice(LINES))
