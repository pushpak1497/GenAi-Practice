# ============================================================
# Question 34 | Medium
# Topic: JSON
# ============================================================
#
# Question:
# Create a student dictionary with name Rahul and age 21. Convert it to a JSON string and print the JSON string. Then convert the JSON string back to a dictionary and print the name.
#
# Input:
# No input required.
#
# Output:
# {"name": "Rahul", "age": 21}
# Rahul
#
# ============================================================
#
# Complete:
# 1. The function / class below
# 2. The Main class below
#
# ============================================================
import json;

def student_to_json(student):
    # Convert the dictionary to a JSON string and return it.
    return json.dumps(student)
    pass


def json_to_student(json_data):
    # Convert the JSON string back to a dictionary and return it.
    return json.loads(json_data)
    pass


class Main:
    def run(self):
        # Create the student dict, print the JSON string, then print the name.
        student = {"name": "Rahul", "marks": 78}
        json=student_to_json(student)
        print(json)
        ans=json_to_student(json)
        print(ans["name"])

        pass


if __name__ == "__main__":
    Main().run()
