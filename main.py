try:
   a = int(input("Enter first number: "))
   b = int(input("Enter second number: "))
   result = a / b

except ZeroDivisionError:
    print("Error: Cannot divide by zero!")

except ValueError:
   print("Error: Please enter valid numbers!")

except Exception as e:
    print("Unexpected error:", e)

else:
    print("Result is:", result)

finally:
    print("Program execution completed.")