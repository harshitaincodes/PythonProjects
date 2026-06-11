# take input from user [stone,paper,scissor]
# import random module
# random input for computer
'''
if user=comp
then Tie
elif user = scissor
comp = paper
you win

'''
import random

values = ["Rock","Paper","Scissor"]
user_input = input("Enter your choice: ")
comp_input = random.choice(values)

if user_input == comp_input:
    print(f"User:{user_input},computer:{comp_input},Game Tie")
elif user_input == "Rock":
    if comp_input == "Paper":
        print(f"User:{user_input},computer:{comp_input},paper covers rock,computer wins")    
    else:
        print(f"User:{user_input},computer:{comp_input},rock breaks scissor,user wins")
elif user_input == "Paper":
    if comp_input == "Rock":
        print(f"User:{user_input},computer:{comp_input},paper covers rock,user wins")
    else:
        print(f"User:{user_input},computer:{comp_input},scissor cuts paper,computer wins")
else:
    if comp_input == "Paper":
        print(f"User:{user_input},computer:{comp_input},scissor cuts paper,user wins")
    else:
        print(f"User:{user_input},computer:{comp_input},rock breaks scissor,computer wins")
       

