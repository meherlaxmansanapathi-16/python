word=input("enter the word:")
n=len(word)
c=list(word)
for i in range(n):
    for j in range(0,n-1-i):
        if c[j]>c[j+1]:
            temp=c[j]
            c[j]=c[j+1]
            c[j+1]=temp
sorted_word = "".join(c)
print(sorted_word)