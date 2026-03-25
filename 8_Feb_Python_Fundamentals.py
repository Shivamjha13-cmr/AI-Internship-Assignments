# Python Fundamentals Practice

# Variables
a = 10
b = 5

print("Value of a:", a)
print("Value of b:", b)

# Conditional Statement
if a > b:
    print("a is greater than b")
else:
    print("b is greater than or equal to a")

# Loop (for loop)
print("\nNumbers from 1 to 5:")
for i in range(1, 6):
    print(i)

# Loop (while loop)
print("\nWhile loop example:")
count = 1
while count <= 3:
    print("Count:", count)
    count += 1

# Function
def greet(name):
    return "Hello " + name

print("\nFunction Output:")
print(greet("Shivam"))