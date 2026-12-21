# Lists to store the names and scores of the three learners
learner_names = []
learner_scores = []


# Helper function to determine Pass or Needs improvement
def get_result(score):
    """Return 'Pass' for scores 50 or above, otherwise 'Needs improvement'."""
    if score >= 50:
        return "Pass"
    return "Needs improvement"


# Collect names and validated scores for 3 learners
for i in range(1, 4):
    name = input(f"Enter name for learner {i}: ").strip()

    while True:
        raw_score = input(f"Enter score for {name} (0-100): ").strip()
        try:
            score = float(raw_score)
        except ValueError:
            print("Invalid input. Please enter a number between 0 and 100.")
            continue

        if 0 <= score <= 100:
            break
        print("Score must be between 0 and 100. Please try again.")

    learner_names.append(name)
    learner_scores.append(score)


# Display the table header with fixed-width columns
line = f"+{'-' * 24}+{'-' * 10}+{'-' * 21}+"
print("\n" + line)
print(f"| {'Learner':<22} | {'Score':<8} | {'Result':<19} |")
print(line)

# Display each learner's name, score, and result
for i in range(len(learner_names)):
    result = get_result(learner_scores[i])
    score_display = int(learner_scores[i]) if learner_scores[i].is_integer() else learner_scores[i]
    print(f"| {learner_names[i]:<22} | {score_display:<8} | {result:<19} |")
    print(line)

# Calculate class average and overall status
class_average = sum(learner_scores) / len(learner_scores)
class_result = "Pass" if class_average >= 50 else "Needs improvement"

# Blank separator row, class average, and class average result
print(f"| {'':<22} | {'':<8} | {'':<19} |")
print(line)
print(f"| {'Class average':<22} | {'':<8} | {class_average:<19.1f} |")
print(line)
print(f"| {'Class average result':<22} | {'':<8} | {class_result:<19} |")
print(line)
