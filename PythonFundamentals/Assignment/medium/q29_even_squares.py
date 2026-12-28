# ============================================================
# Question 29 | Medium
# Topic: List comprehension
# ============================================================
#
# Question:
# Given numbers = [1, 2, 3, 4, 5, 6], use a list comprehension to create a list of squares of the even numbers. Print the new list.
#
# Input:
# No input required.
# Use: numbers = [1, 2, 3, 4, 5, 6]
#
# Output:
# [4, 16, 36]
#
# ============================================================
#
# Complete:
# 1. The function / class below
# 2. The Main class below
#
# ============================================================

def even_squares(numbers):
    # Return squares of the even numbers using a list comprehension.
    return [num*num for num in numbers if num%2==0]
    pass


class Main:
    def run(self):
        # Use numbers = [1, 2, 3, 4, 5, 6], call even_squares, print the list.
        a=input().split()
        a=list(map(int,a));
        ans=even_squares(a)
        print(ans)
        pass


if __name__ == "__main__":
    Main().run()
