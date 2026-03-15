names = set() #set created
name = input("Enter a name: ")
while name != "":   #as long as the user enters something
    names.add(name) #the input will be added to names
    name = input("Enter a name: ")  #user is asked again to enter a name
    if name not in names:       #if the name is not inside the set
        print("New name\n")
    else:                       #if the name is already inside the set
        print("Existing name\n")
for n in names:                 #to print names one below the other
    print(n)       #if you want to print the entire set, just print(names) is enough
#I do not know how to ensure that the repeated names show up again.