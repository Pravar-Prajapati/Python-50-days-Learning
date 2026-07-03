f=open("file.txt")
data=f.read()
print(data)
f.close()

# the same thing can be written like this using with statment :

with open("file.txt") as f:
    print(f.read())