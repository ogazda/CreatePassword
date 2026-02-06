import random

def take_to_pass(all, password, length):
    for i in range(length):
        password.append(random.choice(all))

low_letters = ["a", "b", "c", "d", "e", "f", "g", "h", "i", "j", "k", "l", "m", "n", "o", "p", "q", "r", "s", "t", "u", "v", "w", "x", "y", "z"]
high_letters = ["A", "B", "C", "D", "E", "F", "G", "H", "I", "J", "K", "L", "M", "N", "O", "P", "Q", "R", "S", "T", "U", "V", "W", "X", "Y", "Z"]
numbers = ["0", "1", "2", "3", "4", "5", "6", "7", "8", "9"]
characters = ["!", "@", "#", "$", "%", "^", "&", "*", "(", ")", "-", "_", "+", "=", "?", ".", ",", ";"]
all = low_letters + high_letters + numbers + characters

password = []

pass_length = input("Enter password length (if you don't care just type 'random'): ")

if pass_length == "random":
    pass_length = random.randint(8, 16)
else:
    pass_length = int(pass_length)

take_to_pass(all, password, pass_length)

random.shuffle(password)

print(f"This is your password: {''.join(password)}")

