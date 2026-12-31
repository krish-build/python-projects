import random

def guess_num(max_num,param_attempt):
    secret_num = random.randint(1,max_num)
    attempts=0
    flag=0

    print(f"Guess a number between 1 and {max_num}")
    print(f"Limited attempts are {param_attempt}")

    while attempts<param_attempt:
        num=int(input("Your guess : "))

        if num<1 or num>max_num:
            print("Invalid guess")
        elif num==secret_num:
            attempts+=1
            flag=1
            break
        elif num>secret_num:
            attempts+=1
            print("Too high")
        else:
            attempts+=1
            print("Too low")
        
    if flag==0:
        print("You ran out of attempts\nYou lost!")
        print(f"The secret number was {secret_num}")
    else:    
        print("You won!")
        print(f"You took {attempts} attempts.")
        if attempts<3:
            print("Excellent!")
        elif attempts<5:
            print("Great Job!")
        else:
            print("Good Try!")
        

ans="yes"
while ans == "yes":
    print("1 for Easy")
    print("2 for Medium")
    print("3 for Hard")
    print("4 for Exit")
    choice=int(input("Enter choice"))
    if choice == 1:
        guess_num(20,5)
    elif choice == 2:
        guess_num(50,7)
    elif choice == 3:
        guess_num(100,10)
    elif choice == 4:
        break
    else:
        print("Invalid choice")
    print("Do you want to play again ?")
    ans=input("Enter Yes or No").strip().lower()

