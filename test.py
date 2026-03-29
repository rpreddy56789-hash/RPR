print("Hello, World!")
def add(a,b):
    return a + b
result = add(5, 3)
print("The result of addition is:", result)                 

def subtract(a,b):
    return a - b
result = subtract(5, 3)         


print("The result of subtraction is:", result)

def multiply(a,b):      
    return a * b
result = multiply(5, 3)
print("The result of multiplication is:", result)

def divide(a,b):
    if b != 0:
        return a / b
    else:
        return "Cannot divide by zero"
result = divide(5, 3)
print("The result of division is:", result)
result = divide(5, 0)
print("The result of division is:", result)     
def power(a,b):
    return a ** b
result = power(5, 3)
print("The result of power is:", result)        
def modulus(a,b):
    return a % b
result = modulus(5, 3)              

print("The result of modulus is:", result)      
print("All operations completed successfully!"  )
print("Thanks for hellping"+".\n "+"Bye")
name = input("What's your name? ")
length = len(name)
print("Your name has " + str(length) + " characters.")
print("Hello, " + name + "!")

