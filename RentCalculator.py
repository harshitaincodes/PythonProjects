# Inputs needed are :
# Rent Amount
# food amount
# electricity units used
# rate per unit of electricity
# number of persons living in room

rent = int(input("Enter the Rent amount: "))
food = int(input("Enter the amount spend on food: "))
elec_units = int(input("Enter number of units spend: "))
rate_per_unit = int(input("Enter the rate per unit: "))
bill = elec_units * rate_per_unit
persons = int(input("Enter number of persons: "))

amount = (rent + food + bill) // persons
print(f"The amount for per person is:",amount)