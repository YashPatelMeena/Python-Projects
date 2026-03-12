def add_customer():
    Name = input("Enter the customer name:")
    Acc_No = input("Enter the Account number:")
    Balance = input("Enter the current Balance:")

    f = open("customer.txt", "a")
    f.write(Name + "|" + Acc_No + "|" + Balance + "|" +"\n")
    f.close()
    print("customer added!")

def view_customer():
    try:
        f = open("customer.txt","r")
        print("\n All customer")
        for line in f:
            data = line.strip().split("|")
            print("Name:", data[0], "Acc_No:", data[1], "Balance:", data[2])
        f.close()

    except:
        print("No records found!!")

def search_customer():
    Acc_No = input("Enter the Account no. to search customer:")
    found = False

    try:
        f = open("customer.txt","r")
        for line in f:
            data = line.strip().split("|")
            if data[1] == Acc_No:
                print("\n Customer found")
                print("Name:",data[0],"Balance:",data[2])
                found = True
                break
        f.close()

        if not found:
            print("customer Not found!!")
    except:
        print("No records found!!")

def deposit_money():
    Acc_No = input("Enter the Account number:")
    amount = int(input("Enter deposit amount:"))

    try:
        f = open("customer.txt","r")
        lines = f.readlines()
        f.close()

        myline=[]
        
        f = open("customer.txt","w")
        for line in lines:
            data = line.strip().split("|")

            if data[1] != Acc_No:
                f.write(line)
            else:
                myline.append(data[0])
                myline.append(data[1])
                myline.append(data[2])
        f.close()  

        f=open("customer.txt", "a")
        f.write(myline[0] + "|" + myline[1] + "|" + str(int(myline[2])+amount) + "|" +"\n") 
        print("deposit successfully!!")  
        f.close()
    except:
        print("No records found!!")

def withdraw_money():
    Acc_No = input("Enter the Account number:")
    amount = int(input("Enter withdrawal amount:"))

    try:
        f = open("customer.txt","r")
        lines = f.readlines()
        f.close()

        myline=[]

        f = open("customer.txt","w")
        for line in lines:
            data = line.strip().split("|")

            if data[1] != Acc_No:
                f.write(line)
            else:
                myline.append(data[0])
                myline.append(data[1])
                myline.append(data[2])
        f.close()  

        f=open("customer.txt", "a")

        if int(myline[2]) < amount:
            print("insufficient balance")
            f.write(myline[0] + "|" + myline[1] + "|" + str(int(myline[2])) + "|" +"\n")
        else:    
            f.write(myline[0] + "|" + myline[1] + "|" + str(int(myline[2])-amount) + "|" +"\n")   
            print("withdrawal succesfull!!")
        f.close()
    except:
        print("No records found!!")


def main():
    while True:
        print("\n---Menu---")
        print("1. Add customer")
        print("2. View customer")
        print("3. Search customer")
        print("4. Deposit customer Money")
        print("5. Withdrawal customer Money")
        print("6. Exit")

        choice = input("choose (1-6):")

        if choice == "1":
            add_customer()
        elif choice == "2":
            view_customer()
        elif choice == "3":
            search_customer()
        elif choice == "4":
            deposit_money()
        elif choice == "5":
            withdraw_money()
        elif choice == "6":
            print("bye!!")
            break
        else:
            print("Invalid choice!!")

main()
    