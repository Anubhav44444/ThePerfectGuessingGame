
# The Perfect Guessing Game

import random
n = random.randint(1, 100)
a = -1
guesses = 0
while(a != n):
    guesses +=1
    a = int(input("Guess the number: "))
    if (a>n):
        print("Lower numberplease")
        guesses +=1 
    elif (a<n):
        print("Higher number please")
        guesses +=1 

print(f"Congratulations! You guessed the number {n} in {guesses} attempts.")    

