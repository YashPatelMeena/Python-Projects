import random
choice = random.randint(1,3)
User_move = input("Enter the move:")

if User_move == "Rock" or User_move =="Paper" or User_move == "Scissor":
     print("User Move is :",User_move)
else:
    print("Error.Invalid Input by User!!")     


if choice == 1:
    print("Computer Move is : Rock")
elif choice == 2:
    print("Computer Move is : Paper")
elif choice == 3:
    print("Computer Move is : Scissor")


#if user_move is rock
if choice == 1 and User_move == "Rock":
    print("Tie")
elif choice == 2 and User_move == "Rock":
    print("You Lose!!")
elif choice == 3 and User_move == "Rock":
    print("You Win!!")

#if user_move is paper
elif choice == 1 and User_move == "Paper":
    print("You Win!!")
elif choice == 2 and User_move == "Paper":
    print("Tie!!")
elif choice == 3 and User_move == "Paper":
    print("You Lose!!")

#if user_move is scissor
elif choice == 1 and User_move == "Scissor":
    print("You Lose!!")
elif choice == 2 and User_move == "Scissor":
    print("You Win!!")
elif choice == 3 and User_move == "Scissor":
    print("Tie!!")    
