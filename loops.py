import random
names = ["Mari", "Anna", "Villem", "Jüri"]
"""

for name in names:
    print(name)
print()

for x in range(len(names)):
    print(names[x], random.randint(1,100))
print()

for x in range(1, 5):
    print(x, end=" ")
print('\n') 

for x in range(0,10,2):
    print(x, end="|")
print('\n')

x=0
while x < len(names):
    print(names[x])
    x+=1


"""
ages=[]

for x in range(len(names)):
    ages.append(random.randint(1,122))
    print(str(x+1)+". "+names[x]+ " "+str(ages[x]))
print()

print(names)
print(ages)


