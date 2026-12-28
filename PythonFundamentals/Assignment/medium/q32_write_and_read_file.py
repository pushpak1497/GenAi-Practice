# ============================================================
# Question 32 | Medium
# Topic: File handling
# ============================================================
#
# Question:
# Create a file named notes.txt in the same folder as this script. Write the line Learning Python into it, then read the file and print its contents.
#
# Input:
# No input required.
#
# Output:
# Learning Python
#
# ============================================================
#
# Complete:
# 1. The function / class below
# 2. The Main class below
#
# ============================================================

def write_notes(path, text):
    # Write text into the file at path.
    with open(path,"w") as file:
        file.write(text)
    pass


def read_notes(path):
    with open(path,"r") as file:
            print(file.read())
    pass


class Main:
    def run(self):
        # Write Learning Python to notes.txt, then read and print it.
        write_notes("notes.txt","Learning Python")
        read_notes("notes.txt")
        pass


if __name__ == "__main__":
    Main().run()
