'''marks_sheet={
    "name":"sara",
    "class":"10",
    "biology":"60",
    "chemistry":"65",
    "english":"85",
    "grade":"A"
}
print(marks_sheet)
print(marks_sheet.keys())
print(marks_sheet.values())
print(type(marks_sheet))
marks_sheet["biology"]=70
print(marks_sheet)
print(marks_sheet.pop("class"))
print("the students marks are ",marks_sheet)'''
name=input("enter name:")
print(f"hello!{name}Welcome to python class")
a=int(input("Enter the value:"))
b=int(input("Enter the value:"))
print("The sum of a and b =",a+b)
if (a+b==9) :
    print("true its '9'")
else: 
    print( "wrong, its not '9',try again")
age=int(input("Enter your age:"))
if age>=18: 
    print("eligible to vote")
#else:print("too old to vote")
#if (age>60):print("too old to vote")
else:
    print("your are younger to vote."
,"you will be eligible after",18-age," years.")#if  i put 17 and 1 yr left to eligible to vote how to calculate the yrs left and print after theese yr  u can vote 



"""marks_sheet=[{
    "name":"sara",
    "class":"10",
    "biology":"60",
    "chemistry":"65",
    "english":"85",
    "grade":"A"
},{
    "name":"safa",
    "class":"10",
    "biology":"80",
    "chemistry":"90",
    "english":"88",
    "grade":"A+"
},{   
     "name":"fiza",
    "class":"10",
    "biology":"70",
    "chemistry":"98",
    "english":"68",
    "grade":"A+"
}]
print(marks_sheet)
print(marks_sheet[1])
marks_sheet[1]=3
print(marks_sheet)
print(7+2)"""

