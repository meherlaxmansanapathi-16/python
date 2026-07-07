import random
users_choice=int(input("choose 0 for rock or 1 for paper or 2 for sciccors:"))
computer_choice=random.randint(0,2)
print(computer_choice)
if users_choice>=3 or users_choice<0:
    print("user input is invalid.Please try again.")
else:
    if (users_choice==0 and computer_choice==0) or (users_choice==1 and computer_choice==1) or (users_choice==2 and computer_choice==2):
          print("Its a draw.")
    elif (users_choice==0 and computer_choice==2) or (users_choice==1 and computer_choice==0) or (users_choice==2 and computer_choice==1):
          print("You win.")
    else:
          print("You lose.")