
try:
   num = int(input("enter a number:"))
   print("You entered :",num)
except ValueError:
   print("That is not a number")

def divide(a,b):
    try:
      result = a/b
      print("Result:",result)
      except ZeroDivisionError:
   
