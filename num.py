# Step 1: Input three numbers
a = int(input("Enter first number (a): "))
b = int(input("Enter second number (b): "))
c = int(input("Enter third number (c): "))

print("\nBefore Swapping:")
print("a =", a, "b =", b, "c =", c)

# Step 2: Swap using temporary variable
temp = a
a = b
b = c
c = temp

# Step 3: Print result
print("\nAfter Swapping (a → b, b → c, c → a):")
print("a =", a, "b =", b, "c =", c)
