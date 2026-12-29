while True:
    print("--Calculator--")
    print("1. Addition(+)")
    print("2. Subtraction(-)")
    print("3. Multiplication (*)")
    print("4. Division(/)")
    print("5. Exit")

    choice = input("Select Your Options(1-5):")

    if choice == "5":
        print("Bye Bye! Take Care 💚")
        break
    
    if choice not in ["1", "2", "3", "4"]:
        print("Wrong Option! Select Another: ")
        continue
    
    a = float(input("Enter First Number: "))
    b = float(input("Enter Second Number: "))

    if choice == "1":
        print("Result is ", a+b)
        print("Hey! Are you ready for Next Calculation ")
    elif choice == "2":
        print("Result is ", a-b)
        print("Hey! How are You 🥰")
    elif choice == "3":
        print("Result is ", a*b)
        print("Multiplication Increases Love...💖")
    elif choice == "4":
        if b == 0:
            print("Can't Divide By Zero...")
        else:
            print("Result is ", a/b)
    
    #Another Loop For Continue calculations or not
    while True:
        again = input("Do you want to calculate more? (Y/N) : ").lower()
        if again == "y":
            break
        elif again == "n":
            print("Bye, Bye! Come Again... With Love Linu 🫶")
            exit()
        else:
            print("Type Only Y or N...")
    