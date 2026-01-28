import random
names=input("enter the names one by one separated by camas:")
list=names.split(",")
bill_payer=random.choice(list)
print(f"{bill_payer} should pay the bill")