def division_of_two_numbers(x,y):
    return x//y
try :
    x=int(input("enter the value of x:"))
    y=int(input("enter the value of y:"))
    result=division_of_two_numbers(x,y)
    print("division of two numbers is:",result)
except ZeroDivisionError:
     print("division by zero is not possible.")
except ValueError:
     print("invalid input.Please enter valid input!")


        


