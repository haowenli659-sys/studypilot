import json

with open("assignments.json", "r") as file:
    assignments = json.load(file)

print("1. Add assignment")
print("2. View assignments")
print("3. Mark assignment complete/incomplete")
print("4. Delete assignment")
print("5. Exit")

while True:

    choice = input("Choose an option: ")

    if choice == "1":
        assignment = input("Assignment name: ")
        subject = input("Subject: ")
        due_date = input("Due date: ")
        assignments.append([assignment, subject, due_date])
        with open("assignments.json", "w") as file:
            json.dump(assignments, file)
        print("Assignment added!")

    elif choice == "2":
        print("=== Your Assignments ===")

        for i, assignment in enumerate(assignments, start=1):
            if len(assignment) > 3 and assignment[3]:
                print(f"{i}. ✅ {assignment[0]}")
            else:
                print(f"{i}. ⬜ {assignment[0]}")
            print(f"   Subject: {assignment[1]}")
            print(f"   Due: {assignment[2]}")
            print()

    elif choice == "3":
        print("=== Your Assignments ===")

        for i, assignment in enumerate(assignments, start=1):
            print(f"{i}. {assignment[0]}")

        completed = int(input("Which assignment is complete/incomplete? "))

        if completed >= 1 and completed <= len(assignments):

            if len(assignments[completed - 1]) < 4:
                assignments[completed - 1].append(True)
                print("Assignment marked complete!")

            else:
                assignments[completed - 1][3] = not assignments[completed - 1][3]

                if assignments[completed - 1][3]:
                    print("Assignment marked complete!")
                else:
                    print("Assignment marked incomplete!")

            with open("assignments.json", "w") as file:
                json.dump(assignments, file)

        else:
            print("Invalid assignment number.")

    elif choice == "4":
        print("=== Your Assignments ===")

        for i, assignment in enumerate(assignments, start=1):
            print(f"{i}. {assignment[0]}")

        deleted = int(input("Which assignment do you want to delete? "))

        if deleted >= 1 and deleted <= len(assignments):
            assignments.pop(deleted - 1)

            with open("assignments.json", "w") as file:
                json.dump(assignments, file)

            print("Assignment deleted!")
        else:
            print("Invalid assignment number.")

    elif choice == "5":
        print("Goodbye!")
        break

    else:
        print("Invalid choice. Please choose 1-5.")