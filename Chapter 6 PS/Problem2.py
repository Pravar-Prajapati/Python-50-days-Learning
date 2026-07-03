m1=int(input("Enter your Subject 1 marks : "))
if(m1<=33):
    print("You have Failed the Exam Better Luck Next Time!!")
else:
    m2=int(input("Enter your Subject 2 marks : "))
    if(m2<=33):
        print("You have Failed the Exam Better Luck Next Time!!")
    else:
         m3=int(input("Enter your Subject 3 marks : "))
         if(m3<=33):
             print("You have Failed the Exam Better Luck Next Time!!")
         else:
             total_percentage=(m1+m2+m3)/3
if(total_percentage>40):
    print("You have Passed the Exam")
else:
    print("You have Failed the Exam Better Luck Next Time!!")
