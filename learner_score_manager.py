# Learner Score Manager
# By Mbinda Dhulkifili Abdallah - ID: 338937086

# Function to get result from score
def get_result(score):
    if score >= 50:
        return "Pass"
    else:
        return "Needs improvement"

# Lists to store names and scores
names = []
scores = []

# Ask for 3 learners
for i in range(3):
    name = input(f"Enter name of learner {i + 1}: ")
    names.append(name)

    # Ask for score and validate 0-100
    score = int(input(f"Enter score for {name} (0-100): "))
    while score < 0 or score > 100:
        print("Invalid! Score must be between 0 and 100.")
        score = int(input(f"Re-enter score for {name} (0-100): "))
    scores.append(score)

print("\n--- Results ---")
# Loop to display each learner
for i in range(3):
    result = get_result(scores[i])
    print(f"{names[i]} - Score: {scores[i]} - Result: {result}")

# Calculate average
average = sum(scores) / len(scores)
print(f"\nClass average: {average}")

# Classify class average
if average >= 50:
    print("Class average: Pass")
else:
    print("Class average: Needs improvement")