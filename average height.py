height=(input("Enter the heights using ',':"))
heights=height.split(",")
print(heights)
n=len(heights)
sum=0
for i in heights:
    sum=sum+int(i)
average_height=sum//n
print(average_height)