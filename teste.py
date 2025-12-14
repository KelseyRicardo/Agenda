fone = "(88)22161-5300"
print(fone[0])
fone_split = fone.split(" ")
print(fone_split)
possiveis = ["0","1","2","3","4","5","6","7","8","9","(",")","-"]
if possiveis in fone_split:
    print("True")

for i in range(len(fone)):
    if fone[i] in possiveis:
        print("True")
    else:
        print("False")

fones2 = ["(59)19536-2054","(16)69902-3026"]
fones3 = ["(51)31658-4460"]
fones3.append(fones2)
print(fones3)
fones3 = ["(51)31658-4460"]
fones3.extend(fones2)
print(fones3)

if "ri" in "ariele":
    print("True2")
else:
    print("False2")