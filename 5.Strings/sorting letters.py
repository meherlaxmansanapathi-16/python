word=input("enter the word:")
n=len(word)
i=0
ascii_val=[]
while i<n:
    ascii_val.append(ord(word[i]))
    i=i+1
i=0
for i in range(n):
    for j in range(0,n-i-1):
        if ascii_val[j]>ascii_val[j+1]:
            temp=ascii_val[j]
            ascii_val[j]=ascii_val[j+1]
            ascii_val[j+1]=temp
i=0
sorted_letters=[]
while i<n:
    sorted_letters.append(chr(ascii_val[i]))
    i=i+1
sorted_name="".join(sorted_letters)
print(sorted_name)