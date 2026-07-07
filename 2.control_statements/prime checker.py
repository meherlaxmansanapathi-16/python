n=int(input("Enter the number:"))
def prime_checker(m):
    count=0
    for i in range(1,(m//2)+1):
        if m%i==0:
            count=count+1
    if count>=2:
        print("It is not a prime.")
    else :
        print("It is a prime.")
prime_checker(n)