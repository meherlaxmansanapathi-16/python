hours=int(input("enter the numbers hours worked:"))
rate=int(input("enter the rate per hour:"))
i=1
if(hours<=40):
    gross_pay=hours*rate
else:
    gross_pay=rate*40+(hours-40)*rate*(3/2)
print("the total rate is:",gross_pay)

    