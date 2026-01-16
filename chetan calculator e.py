try:
    num1=float("enter the first number")
    op=input("enter an oprator (+,-,*,/):")
    num2=float(input("enter the first number"))
except ValueError:
  print("Invalid input. please enter valid number")
  exit()
if op=='+':
    result=num1+num2
elif op=='-':
      result=num1-num2
elif op=='*':
     result=num1*num2
elif op=='/':
     
  if num2==0:
    result="Error!division by zero is not allowed."
  else:
     result=num1/num2
else:
    result="Error!Invalid operator."
    
print(f"The result is: {result}")
