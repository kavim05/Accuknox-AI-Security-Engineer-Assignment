
import requests
import matplotlib.pyplot as plt

API_URL = "https://api.slingacademy.com/v1/sample-data/files/student-scores.json"

try:
    
    response = requests.get(API_URL, timeout=30)
    response.raise_for_status()

    data = response.json()

    print("API connected successfully!")
    print("Total students:", len(data))

    subjects = [
        "math_score",
        "history_score",
        "physics_score",
        "chemistry_score",
        "biology_score",
        "english_score",
        "geography_score"
    ]

    student_names = []
    student_averages = []

    for student in data:
        name = student["first_name"] + " " + student["last_name"]

        scores = [
            student[subject]
            for subject in subjects
        ]

        average = sum(scores) / len(scores)

        student_names.append(name)
        student_averages.append(average)

    overall_average = sum(student_averages) / len(student_averages)

    print("\nOverall Average Score:", round(overall_average, 2))

    print("\nStudent Average Scores:")
    print("-" * 40)

    for i in range(min(10, len(student_names))):
        print(
            student_names[i],
            ":",
            round(student_averages[i], 2)
        )

    plt.figure(figsize=(12, 6))

    plt.bar(student_names[:10], student_averages[:10])

    plt.xlabel("Student Names")
    plt.ylabel("Average Score")
    plt.title("Student Average Test Scores")

    plt.xticks(rotation=45)
    plt.tight_layout()

    plt.savefig("student_scores_chart.png")
    plt.show()

    print("\nTask 2 completed successfully!")

except requests.exceptions.RequestException as e:
    print("API Error:", e)

except (KeyError, TypeError, ZeroDivisionError) as e:
    print("Data Processing Error:", e)
