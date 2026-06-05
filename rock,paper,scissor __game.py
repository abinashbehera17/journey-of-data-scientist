import random

comp=random.choice([1,0,-1])
compdict={1:'ROCK',0:'PAPER',-1:'SCISSOR'}
score=0
youstr=input("choose one of these R,P,S ")
yourdict={'R':1,'P':0,'S':-1}
you=yourdict[youstr]


print(f"Your choice is {compdict[you]}")
print(f"comp choice {compdict[comp]}")

if (comp==you):
    print("Draw")

elif(((comp==1)and(you==-1))or((comp==0)and(you==1))or((comp==-1)and(you==0))):
  print("You LOSE")
else:
   print("you WIN")
   score+=1
print(score)



# import random

# compdict = {1: 'Sanke', 0: 'Gun', -1: 'Water'}
# youdict = {'s': 1, 'g': 0, 'w': -1}

# score = 0  # user ka total score

# while True:
#     comp = random.choice([1, 0, -1])
#     youstr = input("\nEnter your choice between s,g,w (or 'q' to quit): ").lower()

#     if youstr == 'q':   # quit condition
#         print(f"\nGame Over! ✅ Your total score = {score}")
#         break

#     if youstr not in youdict:
#         print("Invalid choice! Please enter s, g, or w.")
#         continue

#     you = youdict[youstr]

#     print(f"Your choice: {compdict[you]}")
#     print(f"Comp choice: {compdict[comp]}")

#     if comp == you:
#         print("Draw")

#     elif ((comp == 0 and you == 1) or   # Gun kills Sanke
#           (comp == 1 and you == -1) or  # Sanke drinks Water
#           (comp == -1 and you == 0)):   # Water drowns Gun
#         print("You lose")
#     else:
#         print("You win")
#         score += 1   # user wins → +1 score
