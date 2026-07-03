n=int(input("Enter the number : "))
if(n<=1):
    print("Enter a valid number")
else:
    for i in range (2,n):
        if(n%i)==0:
         print("Number is a not a Prime Number")
        break
    else:
        print("Number is Prime")