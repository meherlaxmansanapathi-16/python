from math import ceil
l=int(input("Enter the length of the wall:"))
b=int(input("Enter the breadth of the wall:"))
area=l*b
def paints_calculation(area):
    c=area/7
    n=ceil(c)
    print(f"Numbers of cans required for painting the wall is {n}")
paints_calculation(area)