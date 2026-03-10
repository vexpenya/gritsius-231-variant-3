import random

secret = random.randint(1, 10)
guess = get_input_timeout(f"Угадай число от 1 до 10: ", 5)

if guess is not None and int(guess) == secret:
    print("Correct!")
else:
    print(f"Too slow, the number was {secret}.")
