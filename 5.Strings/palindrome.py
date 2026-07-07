num=int(input("enter the number:"))
reverse=0
digit=num
while digit>0:
    temp=digit%10
    reverse=reverse*10+temp
    digit=digit//10
if(reverse==num):
    print("the entered number is palindrome")
else:
    print("not a palidrome")
