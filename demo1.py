import random
n=random.randint(2,8) #generate a random number random module 
print(n)# it include both 2 and 8
n1=random.randrange(2,4) # it doesnot include 4 only include 2
print(n1)
l=[10,20,30,40]
lc=random.choice(l) #choice give one the list in the list by choice
print(lc)

 # random module founction
r = random.random()
print(r)

l=[10,20,30,40]# print number in a sequence
random.shuffle(l)
print(l)

u=random.uniform(3,9) #return a float value
print(u)

