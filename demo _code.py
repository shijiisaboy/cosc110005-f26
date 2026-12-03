# Variables to keep track of the number of each hot dog sold
traditional = 0
veggie = 0
curry = 0

while True:
    # Display the menu
    print("\nHot Dog Menu")
    print("1. Traditional Hot Dog")
    print("2. Veggie Dog")
    print("3. Curry Hot Dog")
    print("4. Tally and Exit")

    # Get the user's menu choice
    choice = input("Enter your choice (1-4): ")

    # Check if the user selected Traditional
    if choice == "1":
        try:
            number = int(input("Enter the number of Traditional Hot Dogs sold: "))

            if number < 0:
                print("Please enter a whole number greater than or equal to 0.")
            else:
                traditional += number

        except ValueError:
            print("Invalid input. Please enter a whole number.")

    # Check if the user selected Veggie
    elif choice == "2":
        try:
            number = int(input("Enter the number of Veggie Dogs sold: "))

            if number < 0:
                print("Please enter a whole number greater than or equal to 0.")
            else:
                veggie += number

        except ValueError:
            print("Invalid input. Please enter a whole number.")

    # Check if the user selected Curry
    elif choice == "3":
        try:
            number = int(input("Enter the number of Curry Hot Dogs sold: "))

            if number < 0:
                print("Please enter a whole number greater than or equal to 0.")
            else:
                curry += number

        except ValueError:
            print("Invalid input. Please enter a whole number.")

    # Tally and exit
    elif choice == "4":
        total = traditional + veggie + curry

        print("\n--- Hot Dog Tally ---")
        print("Traditional Hot Dogs:", traditional)
        print("Veggie Dogs:", veggie)
        print("Curry Hot Dogs:", curry)
        print("Total Hot Dogs:", total)

        # Make sure we do not divide by zero
        if total > 0:
            traditional_percent = traditional / total * 100
            veggie_percent = veggie / total * 100
            curry_percent = curry / total * 100

            print(f"Traditional: {traditional_percent:.2f}%")
            print(f"Veggie: {veggie_percent:.2f}%")
            print(f"Curry: {curry_percent:.2f}%")
        else:
            print("No hot dogs were sold.")

        print("Thank you for using the hot dog tally system!")
        break

    # Invalid menu option
    else:
        print("Invalid choice. Please select an option from 1 to 4.")