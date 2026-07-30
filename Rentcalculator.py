try:
    rent = int(input("Enter the rent of the room/flat: "))
    food = int(input("Enter the total amount of food ordered: "))
    electricity_units_spent = int(input("Enter the total electricity units spent: "))
    charge_per_unit = int(input("Enter the charge per unit: "))
    persons = int(input("Enter the number of persons living in that room/flat: "))
except ValueError:
    print("Invalid input. Please enter numeric values.")
    exit(1)

if persons <= 0:
    print("Number of persons must be at least 1.")
    exit(1)

total_bill = electricity_units_spent * charge_per_unit
amount_per_person = round((rent + food + total_bill) / persons, 2)

print(f"Total amount each person has to pay: {amount_per_person}")