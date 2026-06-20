try:
    num1=int(input("Enter a number"))
    num2=int(input("Enter a number"))
    result=num1/num2
    print(f"The result is:{result}")
except ValueError:
    print("Invalid input, Please enter an integer")
except ZeroDivisionError:
    print("cannot divide by zero")
except Exception:
    print("An unexpected error occured")
else:
    print("Division successfully, no exceptions occured")
finally:
    print("Exception of the try-except block is completed")


