num=int(input("enter the number to reverse:"))
reverse=0
while num>0 :
    temp=num%10
    reverse=reverse*10+temp
    num=num//10
print("the reversal of a number is:",reverse)

    
