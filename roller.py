height=int(input("enter the height:"))
age=int(input("enter the age :"))
if height>3:
     print("you are allowed to ride:")
     if age>18:
          print("ticket cost is 80")
     else:
          print("ticket is 40")
else:
     print("you are not allowed to ride.")