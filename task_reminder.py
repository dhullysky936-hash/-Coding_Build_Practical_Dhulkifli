# Task Reminder App
# Built with help of Meta AI (AI coding assistant)
# By Mbinda Dhulkifili Abdallah

tasks = []

print("=== Task Reminder App ===")
print("Enter at least 3 tasks.")

# Ask for 3 tasks using a loop
for i in range(3):
    task = input(f"Enter task {i + 1}: ")
    tasks.append(task)

# Improvement: Ask if user wants to add one more task
extra = input("Do you want to add one more task? (yes/no): ")
if extra.lower() == "yes":
    task = input("Enter task 4: ")
    tasks.append(task)

print("\n--- Your Tasks ---")
# Display tasks in numbered list
for i in range(len(tasks)):
    print(f"{i + 1}. {tasks[i]}")

print(f"\nYou have {len(tasks)} tasks. Good luck!")