import re
password=input("enter the password:")
pattern=r"^(?=.*[a-z])(?=.*[A-Z])(?=.*[0-9])(?=.*[!@#$%^&*]).{8,}$"
if re.match(pattern,password):
    print("valid password")
else:
    print("invalid password!")