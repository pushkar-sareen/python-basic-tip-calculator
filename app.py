# This is a tip calculator Program

print("Welcome to Tip Calculator \n")

total_bill = float(input("What was the total bill :"))
tip_percentage = int(input("How much Tip would you like to give :"))
people = int(input("How many people to split the bill :"))

tip = (total_bill * tip_percentage)/100
each_person = (total_bill + tip)/people

print(f"Each person should pay $ {each_person} ")