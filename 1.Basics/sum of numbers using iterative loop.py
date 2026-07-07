num=int(input("enter the number:"))
digit=0
while num>0:
    temp=num%10
    digit=digit+temp
    num=num//10
print("sum of digits in a number:",digit)
