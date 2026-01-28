import os
print("*********Welcome to the silent aution program*********")
dict={}
name=input("What is the name?")
bid=int(input("What is the bid?"))
dict[name]=bid
bidders=input("Are they any bidders? Type 'yes' or 'no'")
if(bidders=="yes"):
        name=input("What is the name?")
        bid=int(input("What is the bid?"))
        dict[name]=bid
        
        bidders=input("Are they any bidders? Type 'yes' or 'no'")
        os.system("cls")
else:
      print(f"The winner is {name} with {bid}.")  

while True:
    if(bidders=="yes"):
        name1=input("What is the name?")
        bid1=int(input("What is the bid?"))
        dict[name]=bid
        bidders=input("Are they any bidders? Type 'yes' or 'no'")
        os.system("cls")
    else:
        big=name
        for i in name:
            if(dict[i]>dict[name]):
                   big=i
        print(f"The winner is {big} with {dict[big]}.")
        break
                   
        



    