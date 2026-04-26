#~ATM.PY
balance=200000
transactions=[]

#^DISPLAY BALANCE
def display_balance():
    print("ACCOUNT BALANCE")
    print("Current Balance is : Rs",balance)
    
#^DEPOSIT MONEY 
def deposit_money():
    global balance
    print("Deposit money")
    amount=float(input("enter the money to be deosited: Rs"))
    if amount>0:
        balance+=amount
        transactions.append(f"Deposited Rs {amount}")
        print("money deosited sucessfully")
        print("Updated balance : Rs",balance)
        
        
#^WITHDRAW MONEY
def withdraw_money():
    global balance
    print("withdwraw money")
    amount=float(input("enter the money to  withdraw: Rs"))
    if amount<=balance and amount>0:
        balance-=amount
        transactions.append(f"Withdrawn Rs {amount}")
        print("money withdrawn sucessfully")
        print("Remaining balance : Rs",balance)
    elif amount>balance:
        print("insuffiecient balance")
    else:
        print("invalid amount")
        
        
        
#^DISPLAY STATEMENT
def display_statement():
    print("Transaction statement")
    if len(transactions)==0:
        print("No transactions yet")
    else:
        for item in transactions:
            print(item)
            
            
            
#!MAIN BODY
def atm():
    while True:
        print("  ATM MENU ")
        print("1. Display Balance")
        print("2. Deposit Money")
        print("3. Withdraw Money")
        print("4. Display Statement")
        print("5. Exit")

        choice = input("Enter your choice: ")

        if choice == "1":
            display_balance()

        elif choice == "2":
            deposit_money()

        elif choice == "3":
            withdraw_money()

        elif choice == "4":
            display_statement()

        elif choice == "5":
            print("Thank You for Using ATM")
            break

        else:
            print("Invalid Choice")
            
            
atm()
        
    