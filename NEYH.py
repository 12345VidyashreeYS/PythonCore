Balance=10000
PIN=1234
print("Welcome to SBI ATM")
print("\nInsert card here")
option=input("YES or NO: ")
if(option=="YES"):
    print("Enter a 4 digit PIN:")
    digit=int(input())
    if(PIN==digit):
        print("Select language:" \
        "1. Kannada" \
        "2. English" \
        "3. Hindi")
        language=input()
        if(language>="4"):
            print("incorrect Option")
        else:
            print("Select Options: 1.Withdraw, 2.Deposit, 3.Balance Enquirey")
            Options=input()
            if(Options=="1"):
                print("Select account type: Savings, Current")
                account_typeW= input()
                if(account_typeW<="2"):
                    print("Enter a amount to withdraw:")
                    amount=int(input())
                    withdraw_balance=Balance-amount
                    print("Please wait!!!!")
                    print("Collect the Cash")
                    print("Do u want to check the balance!?")
                    user_balanceinput=input("YES or NO: ")
                    if(user_balanceinput=="YES"):
                        print("Your bank balance is:", withdraw_balance)
                else:
                    print("Incorrect Option")
            elif(Options=="2"):
                print("Select account type: Savings, Current")
                account_typeD= input()
                if(account_typeD<="2"):
                    print("Enter a amount to deposit:")
                    deposit_amount=int(input())
                    print(f"Congratulations ur amount {deposit_amount} deposited to ur account")
                    deposit_balance=Balance+deposit_amount
                    print("Your bank balance is:", deposit_balance)
                else:
                    print("Incorrect Option")
            elif(Options=="3"):
                print("Your's Balance Enquirey is ------")
            else:
                print("Option doesnt exist")
            print("Thankyou, Visit Again")
    else:
        print("incorrect PIN")
else:
    print("Thankyou, Visit again!")