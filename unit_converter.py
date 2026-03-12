def Length_converter():
    print("Length converter")
    print("1. Meters to Kilometers")
    print("2. Kilometers to Meters")

    choice = input("choose from 1-2:")
    value = int(input("enter the value:"))

    if choice == "1":
        print(value/1000,"km")
    elif choice == "2":
        print(value*1000,"m")

def Weight_converter():
    print("Weight converter")
    print("1. Grams to Kilograms")
    print("2. Kilograms to Grams")

    choice = input("choose from 1-2:")
    value = int(input("enter the value:"))

    if choice == "1":
        print(value/1000,"kg")
    elif choice == "2":
        print(value*1000,"g")

def Temperature_converter():
    print("Temperature converter")
    print("1. Celcius to Fahrenheit")
    print("2. Fahrenheit to Celcius")

    choice = input("choose from 1-2:")
    value = int(input("enter the value:"))

    if choice == "1":
        print((9/5)*value+32,"F")
    elif choice == "2":
        print((value-32)*5/9,"C")

def main():
    while True:
        print("1. Length converter")
        print("2. Weight converter")
        print("3. Temperature converter")
        print("4. EXIT")

        choice = input("choose from 1-4:")

        if choice == "1":
            Length_converter()
        elif choice == "2":
            Weight_converter()
        elif choice == "3":
            Temperature_converter()
        elif choice == "4":
            print("Exiting the program")
            break
        else :
            print("!! Invalid code")
main()   