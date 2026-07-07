sentence=input("enter the sentence:")
words=sentence.split()
n=len(words)
for i in range(n):
    for j in range(0,n-1-i):
        if words[j]>words[j+1]:
            temp=words[j]
            words[j]=words[j+1]
            words[j+1]=temp
sorted_sentence=" ".join(words)

print(sorted_sentence)