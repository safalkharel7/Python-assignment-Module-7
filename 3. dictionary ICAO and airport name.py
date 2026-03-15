def options():
    options = ["add", "open existing", "quit"]  # thress options available to choose from
    print(f"Choose one option: 1.{options[0]}, 2.{options[1]}, 3.{options[2]}")
    choice_num = int(input("Enter your choice (1-3): "))
    choice = choice_num - 1  # because the first item is stored as 0.
    return choice
list = {}   #dictionary created
choice = 0  #to enter the loop
while choice <= 2 and choice >=0:
    choice = options()  #choice value now comes from the function's returned value
    if choice == 0:
        name = str(input("Enter the name of the airport: "))
        ICAO = str(input("Enter the ICAO of the airport: "))
        list[ICAO] = name #added to the list of airports with ICAO key and name
        print("The details of the airport have been added.\n")
    elif choice == 1:
        ICAO = input("Enter the ICAO of the airport that you want to open: ")
        if ICAO in list:
            print(f"The name of the airport is {list[ICAO]}\n")
        else:
            print(f"The airport with {ICAO} is not in the list.\n")
    elif choice == 2:
        print("Thanks for notifying about your intention to quit")
        break