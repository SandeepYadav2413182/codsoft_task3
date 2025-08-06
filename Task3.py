import random
Len=int(input("Enter the length of the password (more than 4 character) : "))
start=[35,48,65,97,38,57,90,122]
List=[]

for i in range(0,Len):
    List.append(0)

#special case requirement for the password

List[0]=chr(random.randrange(35,38))

#Numeric requirement for the password

List[1]=chr(random.randrange(48,57))

#Upper case requirement for the password

List[2]=chr(random.randrange(65,90))

#Lower case requirement for the password

List[3]=chr(random.randrange(97,122))

for i in range(4,Len):
    index=random.randrange(0,3)
    List[i]=chr(random.randrange(start[index],start[index+4]))
    
# New alteration for randomizing the order of the password element reduced the no of steps from 88 to 60

#$random.shuffle(List)


for i in range(0,Len):
    temporary=List[i]
    seq=random.randrange(0,Len)
    List[i]=List[seq]
    List[seq]=temporary

Str=""
for i in range(0,Len):
    Str=Str+List[i]

print("The Generated password of ",Len,"length is :",Str)

