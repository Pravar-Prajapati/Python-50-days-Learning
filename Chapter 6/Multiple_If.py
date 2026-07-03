a=int(input("Enter your age : "))
# If Statement no:1
if(a%2==0):
    print("Age is Even")
# End of If
# If Statement no:2
if(a>=18):
    print("You are above the age of Consent")
elif(a<0):
    print("Enter the Valid Age")
elif(a==0):
    print("Enter the Valid Age,Age cannot be Zero")
else:
    print("You are below the age of Consent")
# End of If statement