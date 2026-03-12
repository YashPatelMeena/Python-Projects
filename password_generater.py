import random
import string
str1 =""

def get_random_small_alphabet():
    return random.choice(string.ascii_lowercase)

def get_random_large_alphabet():
    return random.choice(string.ascii_uppercase)


for i in range(8):
    random_char = get_random_small_alphabet()
    random_char2 = get_random_large_alphabet()
    choice_No = random.randint(1,9)

    str1=str1 + random.choice([random_char2, random_char ,str(choice_No)])
                              
print(str1)

