# Task 2: Input & Variables
# Collecting student profile details using input() and storing them in variables

student_name = str(input("Enter Student Full Name: "))
roll_number = str(input("Enter Roll Number: "))
program = str(input("Enter Program (e.g., BCA): "))
university = str(input("Enter University Name: "))
city = str(input("Enter City: "))
age = int(input("Enter Age: "))
hobby = str(input("Enter Hobby: "))

# Displaying the collected information
print("\n🎓 Student Profile Summary 🎓")
print(f"Name       : {student_name}")
print(f"Roll No.   : {roll_number}")
print(f"Program    : {program}")
print(f"University : {university}")
print(f"City       : {city}")
print(f"Age        : {age}")
print(f"Hobby      : {hobby}")