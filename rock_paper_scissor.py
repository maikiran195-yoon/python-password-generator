import random
choices=["rock","paper","scissors"]
user_score=0
computer_score=0

play="yes"

while play=="yes":
    computer=random.choice(choices)
    user = input("enter rock,paper or scissors:").lower()
    print("computer chose:",computer)
    if user == computer:
        print("its a tie!")
    elif user=="rock" and computer =="scissors":
        print("🎉 you win!")
        user_score +=1
    elif user=="paper" and computer=="rock":
        print("🎉 you win!") 
        user_score +=1
    elif user=="scissors" and computer=="paper":
        print("🎉 you win!")
        user_score +=1
    elif user not in choices:
        print("❌ invalid choice! please enter rock, paper or scissors.")
    else:
        print("🖥️ computer wins!")     
        computer_score +=1

    print("\nscore")
    print("you:", user_score)
    print("computer:", computer_score)

    play = input("do you want to play again? (yes/no):").lower()
print("Thanks for playing!👋")
 