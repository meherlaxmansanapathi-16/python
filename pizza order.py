size=input("enter the size of the pizza:(s,m,l)")
bill=0 
if size=="s":
    bill=100
elif size=="m":
    bill=200
else:
    bill=300
print(f"pizza bill is {bill}")
