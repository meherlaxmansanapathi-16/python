dict={}
n=int(input("Enter the how many marks you want to enter:"))
for i in range(n):
    i=input("Enter the name of the student:")
    value=int(input("Enter the score of the student:"))
    dict[i]=value
print(dict)
for i in dict:
    if dict[i]<40:
        print(f"{i} got F")
    if dict[i]>40 and dict[i]<=50:
        print(f"{i} got D")
    if dict[i]>50 and dict[i]<=60:
        print(f"{i} got C")
    if dict[i]>60  and dict[i]<=70:
        print(f"{i} got B")
    if dict[i]>70  and dict[i]<=80:
        print(f"{i} got B+")
    if dict[i]>80  and dict[i]<=90:
        print(f"{i} got A") 
    if dict[i]>90  and dict[i]<=100:
        print(f"{i} got A+")
