number=int(input("Enter your number:"))
if number%2==0:
    print("the number is even")
else:
    print("the number is odd")

height=int(input("enter your heighrt in cm:"))
weight=int(input("enter your weight in kg:"))
BMI=weight/(height/100)**2
print("Your BMI is", BMI)
if BMI <= 18.4:

  print("You are underweight.")
elif BMI <= 24.9:
  print("You are healthy.")
elif BMI <= 29.9:
  print("You are over weight.")
elif BMI <= 34.5:
  print("You are severely overweight.")
elif BMI <= 39.9:
  print("You are obese.")
else:
  print("You are sevrely obese")

number=int(input("enter your number:"))
if number > 50:
    print("Your number is greater than 50")
    if(number %2 ==0):
          print("your number is even too")
    else:
         print("your number is else too")


else:
  print("Your number is not greater than 50")

  import datetime
current_time=datetime.datetime.now()
print(current_time)
import calendar
calendar = calendar.calendar(2025)
print(calendar)