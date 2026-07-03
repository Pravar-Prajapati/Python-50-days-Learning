letter='''Dear {name},
You are Selected !
{date}'''
name=str(input("Enter your name: "))
date=(input("Enter the date: "))
print(letter.replace("{name}",name).replace("{date}",date))