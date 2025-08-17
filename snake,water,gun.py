import random 
user= int(input("Enter the choice from user" ))
computer= random.randint(1,4)
print("The choice entered from the computer is: ",computer) 
if(user==computer):
    print("Tie ")
elif(user==1 and computer ==3):
    print("Computer won")
elif(user==2 and computer == 1): 
    print("Computer won")
elif(user==3 and computer== 2):
    print("computer won")

else:
    print("you won") 

