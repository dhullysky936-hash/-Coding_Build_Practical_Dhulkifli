# Debugging Task - Corrected
# By Mbinda Dhulkifili Abdallah

# 1. Convert inputs to int before adding
first_number = int(input("Enter first number: "))
second_number = int(input("Enter second number: "))

total = first_number + second_number
print("Total:", total)

# 2. Use == for comparison, not =
# 3. Fixed colon : and indentation
if total % 2 == 0:
    print("The total is even")
else:
    print("The total is odd")