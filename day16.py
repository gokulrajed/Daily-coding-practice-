import random
print("===== ROCK PAPER SCISSORS GAME =====")
choice = ["rock","paper","scissors"]
computer = random.choice(choices)
user = input("Choose rock, paper, or scissors: ").lower()
if user not in choices:
  print("Invaild choice!Please try again."
        else:
  print("You chose:",user)
  print("Computer chose:",computer)
  if user == computer:
    print("it's a tie!")
  elif user == "rock" and computer == "scissors":
    print("You win!")
  elif user == "paper" and computer == "rock":
    print("You win!")
  elif user == "scissors" and computer == "paper":
    print("You win!")
  else:
    print("Computer wins!")
 print("====THANK YOU FOR PLAYING =====")
    
    
