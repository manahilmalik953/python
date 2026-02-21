name=input("enter name:")
print(f"hello!{name} Welcome to python class")
a=int(input("Enter the value:"))
b=int(input("Enter the value:"))
print("The sum of a and b =",a+b)
if (a+b==9) :
    print("true its '9'")
else: 
    print( "wrong, its not '9',try again")
age=int(input("Enter your age:"))
if age>=18 : 
    print("eligible to vote")
elif age>=50:
  print("too old to vote")
#if (age>60):print("too old to vote")
else:
    print("your are younger to vote."
,"you will be eligible after",18-age," years.")