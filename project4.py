import random
arr1=["stone","paper","scissor"]
cguess=random.choice(arr1)
print("Enter exit to exit game and enter score to see score")
cpoint=0;
upoint=0;
while True:
    uguess=input("Enter your choice")
    if cguess=="stone" and uguess=="stone":
        print("Each")
    elif cguess=="paper" and uguess=="paper":
        print("Ecah")
    elif(cguess=="sizer" and uguess=="sizer"):
        print("Eacj")
    elif cguess=="stone" and uguess=="paper":
        print("You own")
        upoint+=1
    elif cguess=="stone" and uguess=="sizer":
        print("You lose")
        cpoint+=1
    elif cguess=="paper" and uguess=="stone":
        print("you lose")
        cpoint+=1
    elif cguess=="paper" and uguess=="sizer":
        print("You own")
        upoint+=1
    elif(cguess=="sizer" and uguess=="stone"):
        print("You own")
        upoint+=1
    elif(cguess=="sizer" and uguess=="paper"):
        print("You lose")
        cpoint+=1
    elif uguess=="exit":
        exit()
    elif uguess=="score":
        print("Your score is\t",upoint)
        print("Coputer point is\t",cpoint)
        if(upoint>cpoint):
            print("You own")
        elif(cpoint>upoint):
            print("You lose")
        else:
            print("Each")
    else:
        print("Enter valid choice")
        break

