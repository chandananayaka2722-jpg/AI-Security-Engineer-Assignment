import requests
import matplotlib.pyplot as plt

# Fetch student data from API
url = "https://api.slingacademy.com/v1/sample-data/files/student-scores.json"

response = requests.get(url, timeout=30)
response.raise_for_status()
data = response.json()

# Subject score columns
subjects = [
    "math_score",
    "history_score",
    "physics_score",
    "chemistry_score",
    "biology_score",
    "english_score",
    "geography_score"
]

# Calculate each student's average
student_names = []
averages = []

for student in data:
    scores = [
        student[subject]
        for subject in subjects
        if isinstance(student.get(subject), (int, float))
    ]

    if scores:
        name = student["first_name"]
        average = sum(scores) / len(scores)

        student_names.append(name)
        averages.append(average)

# Calculate class average
class_average = sum(averages) / len(averages)

print("Class Average:", round(class_average, 2))

# Display first 10 students
plt.bar(student_names[:10], averages[:10])
plt.xlabel("Students")
plt.ylabel("Average Scores")
plt.title("Student Performance Analysis")
plt.xticks(rotation=45)
plt.tight_layout()
plt.show()
# Calculate overall average score
if averages:
    overall_average = sum(averages) / len(averages)

    print("Student Average Scores:", averages)
    print("Overall Average Score:", overall_average)

    # Create bar chart
    plt.figure(figsize=(10, 6))
    plt.bar(student_names, averages)

    plt.xlabel("Students")
    plt.ylabel("Average Scores")
    plt.title("Student Performance Analysis")

    plt.xticks(rotation=45)
    plt.tight_layout()
    plt.show()
else:
    print("No student score data available.")
