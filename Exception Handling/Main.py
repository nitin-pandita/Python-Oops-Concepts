# Exception Handling in Python

try:
    n = 0
    res = 100 / n

except ZeroDivisionError:
    print("You can't divide by zero")

except ValueError:
    print("Enter a valid Number")

else:
    print("Result is: ", res)

finally:
    print("Execution Completed")


# Raise an exception

def set(age):
    if age < 0:
        raise ValueError("Age cannot be negative")
    print(f"Age set to {age}")


try:
    set(5)

except ValueError as e:
    print(e)