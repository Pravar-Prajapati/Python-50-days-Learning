class Programmer:
    company="Microsoft"
    def __init__(self,name,salary,pin):
        self.name=name
        self.salary=salary
        self.pin=pin
p=Programmer("Pravar",100000,382016)
print(p.company,p.name,p.salary,p.pin)
r=Programmer("Rohan",200000,384265)
print(r.company,r.name,r.salary,r.pin)