import random

computer=random.choice([0,-1])

youcho=input("enter your choice:")

youdict={"r":1,"p":-1,"s":0}

reversedict={1:"rock",-1:"paper",0:"scissor"}

if youcho not in youdict:
    print("invalid choice! Please enter r, p or s.")

else:    
    you=youdict[youcho]
    print(f"you chose {reversedict[you]}\n Computer chose {reversedict[computer]}")

    if(computer==you):
        print("it is a draw")
    else:
        if(computer==-1 and you==1):
                print("computer win!")
                    
        elif(computer==1 and you==-1):
                print(" You win!")
        elif(computer==-1 and you==0):
                    print(" You win!")
        elif(computer==0 and you==-1):
                print("computer win!")
        elif(computer==1 and you==0):
                print("computer win!")
        elif(computer==0 and you==1):
                print(" You win!")
        else:
            print("something went wrong")