# ============================================================
# Question 11 | Easy
# Topic: if-elif-else
# ============================================================
#
# Question:
# Accept marks as an integer. Print Grade A if marks >= 90, Grade B if marks >= 75, otherwise Fail.
#
# Input:
# 82
#
# Output:
# Grade B
#
# ============================================================
#
# Complete:
# 1. The function / class below
# 2. The Main class below
#
# ============================================================

def grade(marks):
    # Return Grade A, Grade B, or Fail.
    if(marks>=90 and marks<100):
        return 'A'
    elif(marks>=75 and marks<90):
        return 'B'
    else:
        return 'Fail'
    pass


class Main:
    def run(self):
        # Accept marks, call grade, print the result.
        m=int(input())
        ans=grade(m)
        print(f"Grade {ans}")
        pass


if __name__ == "__main__":
    Main().run()
