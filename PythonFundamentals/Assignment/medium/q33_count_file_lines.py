# ============================================================
# Question 33 | Medium
# Topic: File handling
# ============================================================
#
# Question:
# Create a file named sample.txt with exactly these three lines: Python, GenAI, Assignment. Then read the file and print the number of lines.
#
# Input:
# No input required.
#
# Output:
# Lines: 3
#
# ============================================================
#
# Complete:
# 1. The function / class below
# 2. The Main class below
#
# ============================================================

def write_sample_file(path):
    # Create sample.txt with the three required lines.
    a=["Python\n", "GenAI\n", "Assignment\n"]
    with open(path,"w") as file:
        file.writelines(a)
    pass


def count_file_lines(path):
    # Return the number of lines in the file.
    with open(path,"r") as file:
        lines=file.readlines()
        count=0;
        for line in lines:
            count+=1
    return count;
    pass


class Main:
    def run(self):
        # Create sample.txt, call count_file_lines, print the result.
        write_sample_file("sample.txt")
        ans=count_file_lines("sample.txt")
        print(ans)
        pass


if __name__ == "__main__":
    Main().run()
