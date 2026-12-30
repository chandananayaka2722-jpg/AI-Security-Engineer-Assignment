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
