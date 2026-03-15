months = ("January", "February", "March", "April", "May", "June", "July", "August", "September", "October", "November", "December")
month_number = int(input("Enter month number (1-12): "))
month = months[month_number-1] #numbering in tuple starts from 0 same as lists.
seasons = ("spring", "summer", "autumn", "winter")
if month_number in {0, 1, 11}: #if month number is 0,1, or 11.
    season = seasons[3]         #it's fourth season from the seasons list.
elif month_number in {2, 3, 4}:
    season = seasons[0]
elif month_number in {5, 6, 7}:
    season = seasons[1]
elif month_number in {8, 9, 10}:
    season = seasons[2]
print(f"\nThe month number {month_number} is {month} and it falls on {season}.")