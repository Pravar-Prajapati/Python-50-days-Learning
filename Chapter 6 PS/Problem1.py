a1=int(input("Enter the First Number : "))
a2=int(input("Enter the Second Number : "))
a3=int(input("Enter the Third Number : "))
a4=int(input("Enter the Fourth Number : "))

if(a1>a2 and a1>a3 and a1>a4):
    print("First Number is the largest among four")
elif(a2>a1 and a2>a3 and a2>a4):
    print("Second Number is the largest among four")
elif(a3>a1 and a3>a2 and a3>a4 ):
    print("Third Number is the largest among four")
else:
    print("Fourth Number is the largest among four")