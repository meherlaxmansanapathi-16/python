Type=input("Type 'encrypt' for encryption, type 'decrypt' for decryption:")
if Type=="encrypt":
    message=input("Type your message:")
    msg=[]
    msg=list(message)
    n=len(msg)
    alpha="a,b,c,d,e,f,g,h,i,j,k,l,m,n,o,p,q,r,s,t,u,v,w,x,y,z"
    list_alpha=[]
    list_alpha=alpha.split(",")
    m=len(list_alpha)
    shift_number=int(input("Enter the shift number:"))
    for i in range(n):
        for j in range(m):
            if msg[i]==list_alpha[j]:
                if j+shift_number>25:
                     msg[i]=list_alpha[j+shift_number-26]
                else:
                    msg[i]=list_alpha[j+shift_number]
                break
    print(f"Here the encrypted message: {''.join(msg)}")
if Type=="decrypt":
    message=input("Type your message:")
    msg=[]
    msg=list(message)
    n=len(msg)
    alpha="a,b,c,d,e,f,g,h,i,j,k,l,m,n,o,p,q,r,s,t,u,v,w,x,y,z"
    list_alpha=[]
    list_alpha=alpha.split(",")
    m=len(list_alpha)
    shift_number=int(input("Enter the shift number:"))
    for i in range(n):
        for j in range(m):
            if msg[i]==list_alpha[j]:
                if j-shift_number<0:
                     msg[i]=list_alpha[j-shift_number+26]
                else:
                    msg[i]=list_alpha[j-shift_number]
                break
    print(f"Here the decrypted message: {''.join(msg)}")
while(True):
  Tell=input("Type 'yes' if you want to go again. Otherwise type 'no'.")
  if Tell=="yes":
    Type=input("Type 'encrypt' for encryption, type 'decrypt' for decryption:")
    if Type=="encrypt":
        message=input("Type your message:")
        msg=[]
        msg=list(message)
        n=len(msg)
        alpha="a,b,c,d,e,f,g,h,i,j,k,l,m,n,o,p,q,r,s,t,u,v,w,x,y,z"
        list_alpha=[]
        list_alpha=alpha.split(",")
        m=len(list_alpha)
        shift_number=int(input("Enter the shift number:"))
        for i in range(n):
             for j in range(m):
                if msg[i]==list_alpha[j]:
                    if j+shift_number>25:
                         msg[i]=list_alpha[j+shift_number-26]
                    else:
                        msg[i]=list_alpha[j+shift_number]
                    break
        print(f"Here the encrypted message: {''.join(msg)}")
    if Type=="decrypt":
        message=input("Type your message:")
        msg=[]
        msg=list(message)
        n=len(msg)
        alpha="a,b,c,d,e,f,g,h,i,j,k,l,m,n,o,p,q,r,s,t,u,v,w,x,y,z"
        list_alpha=[]
        list_alpha=alpha.split(",")
        m=len(list_alpha)
        shift_number=int(input("Enter the shift number:"))
        for i in range(n):
            for j in range(m):
                if msg[i]==list_alpha[j]:
                    if j-shift_number<0:
                         msg[i]=list_alpha[j-shift_number+26]
                    else:
                         msg[i]=list_alpha[j-shift_number]
                    break
        print(f"Here the decrypted message: {''.join(msg)}")
  else:
      print("Goodbye")
      break   