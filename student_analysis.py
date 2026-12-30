import matplotlib.pyplot as plt

students = ["A", "B", "C", "D", "E"]
scores = [75, 85, 65, 90, 80]

average = sum(scores) / len(scores)

print("Average Score:", average)

plt.bar(students, scores)
plt.xlabel("Students")
plt.ylabel("Scores")
plt.title("Student Performance Analysis")

plt.show()
