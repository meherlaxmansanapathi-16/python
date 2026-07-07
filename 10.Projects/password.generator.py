import random
print("Welcome to the passowrd generator!")
n1=int(input("How many letters would you like in your passowrd?\n"))
n2=int(input("How many symbols you like?\n"))
n3=int(input("How many numbers you like?\n"))
letters="a b c d e f g h i j k l m n o p q r s t u v w x y z A B C D E F G H I J K L M N O P Q R S T U V W X Y Z"
list_letters=letters.split(" ")
symbols="! @ # $ % ^ & * ( )"
list_symbols=symbols.split(" ")
numbers="1 2 3 4 5 6 7 8 9 0"
list_numbers=numbers.split(" ")
name1=""
for i in range(n1):
    l=random.choice(list_letters)
    name1=name1+l   
for i in range(n2):
   s=random.choice(list_symbols)
   name1=name1+s
for i in range(n3):
    n=random.choice(list_numbers)
    name1=name1+n
list=list(name1)
random.shuffle(list)
password=""
for i in list:
    password=password+i
print(password)