# ============================================================
# Question 19 | Easy
# Topic: Variables
# ============================================================
#
# Question:
# Accept two integers into variables a and b, swap their values, and print the swapped values.
#
# Input:
# 3
# 8
#
# Output:
# a = 8
# b = 3
#
# ============================================================
#
# Complete:
# 1. The function / class below
# 2. The Main class below
#
# ============================================================

def swap_numbers(a, b):
    # Return the swapped values.
    return b,a;
    pass


class Main:
    def run(self):
        # Accept two integers, call swap_numbers, print the swapped values.
        a1=int(input())
        b1=int(input())
        a,b=swap_numbers(a1,b1)
        print(f"a = {a}") 
        print(f"b = {b}") 
        pass


if __name__ == "__main__":
    Main().run()
