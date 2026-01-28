def fibo(n):
    i=3
    n1=0
    n2=1
    print(n1,n2,end=" ")
    while(i<=n):
        n3=n1+n2
        n1=n2
        n2=n3
        i=i+1
        print(n3,end=" ")
n=int(input("enetr the number for fibonacci seies:"))
fibo(n)





