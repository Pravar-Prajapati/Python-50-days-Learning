marks={
    "Pravar":50,
    "Lakhya":23,
    "Rohan":40
}
# print(marks.items())
# print(marks.keys())
# print(marks.values())
marks.update({"Pravar":54,"Ramu":34})
print(marks.get("Laxman"))#Return None
# print(marks["Laxman"])#Retrun an error
# marks.pop("Pravar")
print(marks)
print(len(marks))