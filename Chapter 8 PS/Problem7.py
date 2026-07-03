def rem(L,word):
    n=[]
    for item in L:
        if not(item==word):
            n.append(item.strip(word))
    return n
L=["Pravar","Rohan","Pratik","an","Kishan"]
print(rem(L,"an")) 