# Task 3: Operators Demonstration

# Input two numbers from the user
num1 = int(input("Enter the first number: "))
num2 = int(input("Enter the second number: "))

print("\n Arithmetic Operators:")
print(f"{num1} + {num2} = {num1 + num2}")
print(f"{num1} - {num2} = {num1 - num2}")
print(f"{num1} * {num2} = {num1 * num2}")
print(f"{num1} / {num2} = {num1 / num2}")
print(f"{num1} % {num2} = {num1 % num2}")
print(f"{num1} ** {num2} = {num1 ** num2}")
print(f"{num1} // {num2} = {num1 // num2}")

print("\n Assignment Operators:")
a = num1
print(f"Initial a = {a}")
a += num2
print(f"a += {num2} → {a}")
a -= num2
print(f"a -= {num2} → {a}")
a *= num2
print(f"a *= {num2} → {a}")
a /= num2
print(f"a /= {num2} → {a}")
a %= num2
print(f"a %= {num2} → {a}")
a **= num2
print(f"a **= {num2} → {a}")
a //= num2
print(f"a //= {num2} → {a}")

print("\n Comparison Operators:")
print(f"{num1} == {num2} → {num1 == num2}")
print(f"{num1} != {num2} → {num1 != num2}")
print(f"{num1} > {num2} → {num1 > num2}")
print(f"{num1} < {num2} → {num1 < num2}")
print(f"{num1} >= {num2} → {num1 >= num2}")
print(f"{num1} <= {num2} → {num1 <= num2}")

print("\n Logical Operators:")
x = num1 > 0
y = num2 > 0
print(f"num1 > 0 and num2 > 0 → {x and y}")
print(f"num1 > 0 or num2 > 0 → {x or y}")
print(f"not(num1 > 0) → {not x}")

print("\n Identity Operators:")
print(f"num1 is num2 → {num1 is num2}")
print(f"num1 is not num2 → {num1 is not num2}")

print("\n Membership Operators:")
sample_list = [num1, num2, 100]
print(f"{num1} in {sample_list} → {num1 in sample_list}")
print(f"50 not in {sample_list} → {50 not in sample_list}")