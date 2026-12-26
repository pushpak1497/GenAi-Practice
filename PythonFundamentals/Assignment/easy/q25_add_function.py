# ============================================================
# Question 25 | Easy
# Topic: Functions
# ============================================================
#
# Question:
# Write a function add(a, b) that returns the sum of two numbers. Accept two integers, call the function, and print the result.
#
# Input:
# 10
# 20
#
# Output:
# 30
#
# ============================================================
#
# Complete:
# 1. The function / class below
# 2. The Main class below
#
# ============================================================

def add(a, b):
    # Return the sum of a and b.
    return a+b
    pass


class Main:
    def run(self):
        # Accept two integers, call add, print the result.
        a=int(input())
        b=int(input())
        ans=add(a,b);
        print(ans)
        pass


if __name__ == "__main__":
    Main().run()
