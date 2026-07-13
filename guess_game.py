import random
secret=random.randint(1,10)
guess=0
attempts=0
while guess !=secret:
    guess=int(input("guess a number between 1 and 10:"))
    attempts+=1
if guess<secret:
    print("📈 too low! try again.")
elif guess>secret:
    print("📉 too high! try again.")
else:
    print("🎉congratulations! you guessed correctly.")
    print("you guessed it in",attempts,"attempts.")


