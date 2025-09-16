show_balance = 10000

def showBalance():
    print(f'\nBalance = {show_balance}')
    
    

def depositAmount():
    global show_balance
    amount = input('Enter the amount to Deposit: ')
    print('---------')
    show_balance += int(amount)
    print(f'{amount} added successfully!✅')
    

def withdraw():
    global show_balance
    amount = input('\nEnter the amount to withdraw: ')
    print('---------')
    show_balance -= int(amount)
    print(f'\n{amount} is withdrawn successfully!✅')

    
def menu():
    while True :
        print('\n==== ATM MENU ====\n')
        print('(1) CHECK BALANCE')
        print('(2) DEPOSIT')
        print('(3) WITHDRAW')
        print('(4) EXIT')
        print('--------')
        
        choice = input('\nChoose 1 - 4 : ')
        print('--------')
        if choice == '1':
            showBalance()
        elif choice == '2':
            depositAmount()
        elif choice == '3':
            withdraw()
        elif choice == '4':
            print('\nExiting...')
            break
        else:
            print('\n❌ Try again!')


menu()
