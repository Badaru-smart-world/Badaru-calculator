print("==============================")
print("     BADARU CALCULATOR")
print("==============================")

while True:
    print("\nChoose an operation:")
    print("1. Addition (+)")
    print("2. Subtraction (-)")
    print("3. Multiplication (*)")
    print("4. Division (/)")
    print("5. Percentage (%)")
    print("6. Exit")

    choice = input("\nEnter choice: ")

    if choice == "6":
        print("Thank you for using BADARU CALCULATOR!")
        break

    if choice not in ["1", "2", "3", "4", "5"]:
        print("Invalid choice!")
        continue

    try:
        a = float(input("Enter first number: "))
        b = float(input("Enter second number: "))

        if choice == "1":
            print("Answer:", a + b)

        elif choice == "2":
            print("Answer:", a - b)

        elif choice == "3":
            print("Answer:", a * b)

        elif choice == "4":
            if b == 0:
                print("Cannot divide by zero!")
            else:
                print("Answer:", a / b)

        elif choice == "5":
            print("Percentage:", (a / 100) * b)

    except ValueError:
        print("Please enter valid numbers.")
