# ============================================================
# Question 04 | Easy
# Topic: if-else
# ============================================================
#
# Question:
# Accept an integer and print whether it is even or odd.
#
# Input:
# 7
#
# Output:
# 7 is odd
#
# ============================================================
#
# Complete:
# 1. The function / class below
# 2. The Main class below
#
# ============================================================

def even_or_odd(n):
    # Return "even" or "odd".
    if(n%2==0):
        return "even"
    else:
        return "odd"
    pass


class Main:
    def run(self):
        # Accept an integer, call even_or_odd, print the result.
        a=int(input())
        ans=even_or_odd(a);
        print(f"{a} is {ans}")
        pass


if __name__ == "__main__":
    Main().run()
