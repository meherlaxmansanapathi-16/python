x=int(input("enter the value of x:"))
y=int(input("enter the value of y:"))
if(x>y):
    b=x
    s=y
else :
    b=y
    s=x
i=s
while i<=b:
    if(i%7==0) and (i%5!=0):
          print(i)
    i=i+1
    
      

