# SMART CAMPUS INFORMATION SYSTEM
import os

students = []

# ------------------ MODULE 1 ------------------
def student_registration():
    name = input("Enter Student Name: ")
    score = float(input("Enter Exam Score: "))

    if score >= 90:
        grade = "A"
        remark = "Excellent"
    elif score >= 75:
        grade = "B"
        remark = "Very Good"
    elif score >= 60:
        grade = "C"
        remark = "Good"
    elif score >= 40:
        grade = "D"
        remark = "Average"
    else:
        grade = "F"
        remark = "Needs Improvement"

    print("\nStudent Report")
    print("Name:", name)
    print("Score:", score)
    print("Grade:", grade)
    print("Remark:", remark)

    students.append({"name": name, "score": score})


# ------------------ MODULE 2 ------------------
def course_enrollment():
    courses = []
    max_courses = 5

    while True:
        if len(courses) >= max_courses:
            print("Maximum course limit reached!")
            break

        course = input("Enter Course Name (done to stop): ")

        if course.lower() == "done":
            break

        credits = input("Enter Credits: ")

        if not credits.isdigit():
            print("Invalid Credits")
            continue

        credits = int(credits)

        if credits <= 0:
            print("Credits must be positive")
            continue

        courses.append((course, credits))

    print("\nEnrolled Courses")
    for c, cr in courses:
        print(c, "-", cr, "Credits")


# ------------------ MODULE 3 ------------------
def student_records():
    data = [
        {"name": "Priya", "age": 20, "grades": [85, 90, 78]},
        {"name": "Rahul", "age": 21, "grades": [72, 88, 91]},
        {"name": "Anita", "age": 19, "grades": [95, 89, 92]}
    ]

    print("\nStudent Records")
    for s in data:
        print(s)

    eventA = {"Priya", "Rahul", "Anita"}
    eventB = {"Rahul", "Anita", "Sneha"}

    print("Common Participants:", eventA & eventB)
    print("All Participants:", eventA | eventB)


# ------------------ MODULE 4 ------------------
def search_sort_students():
    ids = [105, 102, 110, 108, 101, 115]

    ids.sort()

    print("Sorted IDs:", ids)

    target = int(input("Enter ID to Search: "))

    if target in ids:
        print("ID Found at Index", ids.index(target))
    else:
        print("ID Not Found")


# ------------------ MODULE 5 ------------------
def calculate_fee():
    tuition = float(input("Enter Tuition Fee: "))
    hostel = float(input("Enter Hostel Fee: "))
    transport = float(input("Enter Transport Fee: "))

    total = tuition + hostel + transport

    print("Total Fee =", total)


# ------------------ MODULE 6 ------------------
def file_manager():

    with open("student_records.txt", "w") as file:
        file.write("ID,Name,Marks\n")
        file.write("101,Arjun,85\n")
        file.write("102,Meera,92\n")
        file.write("103,Ravi,76\n")

    print("Records Written Successfully")

    with open("student_records.txt", "r") as file:
        print(file.read())


# ------------------ MODULE 7 ------------------
def directory_scanner():

    path = input("Enter Directory Path: ")

    try:
        if not os.path.exists(path):
            raise FileNotFoundError

        for root, dirs, files in os.walk(path):
            print(root)

            for f in files:
                print("   ", f)

    except FileNotFoundError:
        print("Invalid Directory Path")


# ------------------ MODULE 8 ------------------
def performance_analytics():

    try:
        import numpy as np
        import pandas as pd
        import matplotlib.pyplot as plt

        df = pd.read_csv("student_performance.csv")

        print(df.head())

        scores = df[["Math", "Science", "English"]].to_numpy()

        print("Mean:", np.mean(scores, axis=0))
        print("Median:", np.median(scores, axis=0))
        print("Std Dev:", np.std(scores, axis=0))

        subjects = ["Math", "Science", "English"]
        means = np.mean(scores, axis=0)

        plt.bar(subjects, means)
        plt.title("Average Scores")
        plt.show()

    except ModuleNotFoundError:
        print("Install numpy pandas matplotlib first")

    except FileNotFoundError:
        print("student_performance.csv not found")


# ------------------ MAIN DASHBOARD ------------------
while True:

    print("\n===== SMART CAMPUS INFORMATION SYSTEM =====")
    print("1. Student Registration")
    print("2. Course Enrollment")
    print("3. Student Records")
    print("4. Search & Sort Student IDs")
    print("5. Fee Calculation")
    print("6. File Manager")
    print("7. Directory Scanner")
    print("8. Performance Analytics")
    print("9. Exit")

    choice = input("Enter Choice: ")

    if choice == "1":
        student_registration()

    elif choice == "2":
        course_enrollment()

    elif choice == "3":
        student_records()

    elif choice == "4":
        search_sort_students()

    elif choice == "5":
        calculate_fee()

    elif choice == "6":
        file_manager()

    elif choice == "7":
        directory_scanner()

    elif choice == "8":
        performance_analytics()

    elif choice == "9":
        print("Thank You")
        break

    else:
        print("Invalid Choice")