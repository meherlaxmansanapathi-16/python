list_1=list(map(int,input("enter the elements:").split()))
for item in reversed(list_1):
    print(item,end=" ")

my_list=list(map(int,input("enter the elements:\n").split()))
item1=my_list[::-1]
print(item1)

list_2=list(map(int,input("enter the elements:").split()))
list_2.reverse()
for item_2 in list_2:
    print(item_2,end=" ")