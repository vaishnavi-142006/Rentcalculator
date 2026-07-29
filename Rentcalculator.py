#Inputs we have to take from user
#Total rent
#total food ordered for snacking
#Electricity units spent
#Charge per unit
#Total persons living in that room/flat

#Output
#Total amount you have to pay
try:
    Rent=float(input("Enter the rent of the room/flat: "))
    if Rent<0:
        raise Exception("Rent can not be negative")
    Food=float(input("Enter the total amount of food ordered: "))
    if Food<0:
        raise Exception("Amount of food ordered can not be negative")
    Electricity_units_spend=float(input("Enter the total of electricity spend: "))
    if Electricity_units_spend<0:
        raise Exception("Electricity units can not be negative")
    Charge_per_unit=float(input("Enter the charge per unit: "))
    if Charge_per_unit<=0:
        raise Exception("Charge per unit can not be negative or zero")
    persons=int(input("Enter the number of persons living in that room/flat: "))
    if persons<=0:
        raise Exception("Number of persons living in the room/flat can not be negative or zero")
    Total_bill=Electricity_units_spend*Charge_per_unit

    Output=(Rent+Food+Total_bill) // persons

    print("Total amount you have to pay is:",Output)
except Exception as e:
    print(e)
