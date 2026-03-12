while True:
    a = int(input("Enter the value of a:"))
    choose_opreator = input("Enter the operator:")
    b = int(input("Enter the value of b:"))

    if choose_opreator == "+":
            c=a+b
            print("Result =",c)

    elif choose_opreator == "-":
            c=a-b
            print("Result =",c)
   
    elif choose_opreator == "*":
            c=a*b
            print("Result =",c)

    elif choose_opreator == "/":
            c=a/b
            print("Result =",c)  

    elif choose_opreator == "%":
            c=a%b
            print("Result =",c) 
    
    else:
        print("!!nvalid input given by User")    

    run_again = input("\nDo you want to run this Again:")
    if run_again == "No":
        print("Thanks!!")
        break