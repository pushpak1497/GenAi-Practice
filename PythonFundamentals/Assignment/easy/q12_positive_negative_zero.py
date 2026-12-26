# ============================================================
# Question 12 | Easy
# Topic: Conditions
# ============================================================
#
# Question:
# Accept an integer and print whether it is Positive, Negative, or Zero.
#
# Input:
# -3
#
# Output:
# Negative
#
# ============================================================
#
# Complete:
# 1. The function / class below
# 2. The Main class below
#
# ============================================================

def classify_number(n):
    # Return Positive, Negative, or Zero.
    if(n>0):
        return "Positive"
    elif (n<0):
        return "Negative"
    else:
        return "Zero"
    pass


class Main:
    def run(self):
        # Accept an integer, call classify_number, print the result.
        n=int(input())
        ans=classify_number(n)
        print(ans)
        pass


if __name__ == "__main__":
    Main().run()
