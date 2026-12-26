# ============================================================
# Question 20 | Easy
# Topic: Arithmetic
# ============================================================
#
# Question:
# Accept the length and width of a rectangle and print its area.
#
# Input:
# 5
# 4
#
# Output:
# Area: 20
#
# ============================================================
#
# Complete:
# 1. The function / class below
# 2. The Main class below
#
# ============================================================

def rectangle_area(length, width):
    # Return the area of the rectangle.
    return length*width;
    pass


class Main:
    def run(self):
        # Accept length and width, call rectangle_area, print the result.
        l=int(input())
        b=int(input())
        ans=rectangle_area(l,b)
        print(f"Area: {ans}")
        pass


if __name__ == "__main__":
    Main().run()
