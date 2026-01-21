def main():
    students = {
        "S001": {"name": "Aarav", "marks": {"math": 88, "science": 91, "english": 79}},
        "S002": {"name": "Diya", "marks": {"math": 95, "science": 89, "english": 92}},
        "S003": {"name": "Kabir", "marks": {"math": 76, "science": 84, "english": 80}},
    }

    sid = input("Enter student ID (S001/S002/S003): ").strip().upper()

    if sid in students:
        student = students[sid]
        name = student["name"]
        marks = student["marks"]
        total = sum(marks.values())
        avg = total / len(marks)

        print(f"Name: {name}")
        print("Marks:")
        for subject, score in marks.items():
            print(f"  {subject}: {score}")
        print(f"Total: {total}")
        print(f"Average: {avg}")
    else:
        print("Student ID not found")


if __name__ == "__main__":
    main()
