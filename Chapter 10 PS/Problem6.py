from random import randint
class train:
    def __init__(slf,trainNo):#for good practice we use self
        slf.trainNo=trainNo
    def book(Pravar,fro,to):
        print(f"The ticket is booked in train no: {Pravar.trainNo} from {fro} to {to}")
    def getStatus(self):
        print(f"The train no: {self.trainNo} is on time")
    def getFare(self,fro,to):
        print(f"Ticket fare in train no: {self.trainNo} from {fro} to {to} is {randint(222,5555)}")

t=train(1523)
t.book("Patan","Gandhinagar")
t.getStatus()
t.getFare("Patan","Gandhinagar")    