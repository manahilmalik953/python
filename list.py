         #   o      1      2      3       4
studentname=["ali","safa","sara","umer","saram"]
#              -5  -4       -3       -2     -1
print(studentname)
print(studentname[1])
print(studentname[3])
print(studentname[2:4])#will print sara and umer 
print(studentname[2:])#will print from sara till the last 
print(studentname[:4])#it will print from start till umer 
print(studentname[-4:-2])#will print safa and sara an dfrom left to right always write the left value first and the right value is always ignored 
print(studentname[-3:-1])#will print sara and umer
print(studentname[-2:])#will print umer and saram
print(studentname[-1])#only saram 
print(studentname[-3])
print(studentname[-5:-3])#print ali and safa 

print(studentname[-4:])
print(studentname[:-2])#print ali safa sara 
print(studentname[-3:-1])# print sara and umer
print("The absent students are",studentname[-3:-1])
#if the below 50 are umer and ali then how to write 
print("The students below 50% are",studentname[-2],studentname[-1])
print("The students below 50% are",studentname[-2],"and",studentname[0])
print(len(studentname))
print(len(studentname[-2]))
print(len(studentname[1:3]))
print(type(studentname))
print(type(studentname[4]))
studentname[1]="fiza"#it replace the index 1 i.e., sara with fiza and remove the string sara and place fiza it doesnt change the index  
studentname.insert(3,"umair")
print(studentname)
studentname.append("aliza")
print(studentname)
print(studentname[-1])
studentname.pop()
print(studentname)
print(studentname[-1])
studentname.reverse()
print(studentname)
print(studentname[-1])





