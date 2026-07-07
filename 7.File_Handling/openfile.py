word=input("enter word to find:")
f=open("random1.txt","r")
found=False
for line in f:
    if word in line:
        print(line.strip())
        found=True
f.close()
if not found:
    print("the entered word is not found!")