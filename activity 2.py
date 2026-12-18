try:
    num1,num2 = eval(input("Enter two numbers separated by a comma: "))
    result = num1 / num2
    print("result:", result) 
except ZeroDivisionError:
    print("Error: Division by zero is not allowed.")
except SyntaxError:
    print("Error: Invalid input. Please enter two numbers separated by a comma.")
except:
    print("wrong input")
else:
    print("no exceptions")
finally:
    print("Execution completed.")