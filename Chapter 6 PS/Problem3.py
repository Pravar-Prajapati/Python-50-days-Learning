p1="make lot of money"
p2="buy now"
p3="subscribe this"
p4="click this"
comment=input("Enter Your Comment : ")
if((p1 in comment) or (p2 in comment) or (p3 in comment) or (p4 in comment)):
    print("This is a SPAM comment")
else:
    print("This is a healthy Comment")