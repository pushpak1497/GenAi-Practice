# ============================================================
# Question 05 | Easy
# Topic: if-elif-else
# ============================================================
#
# Question:
# Accept three integers and print the largest value.
#
# Input:
# 12
# 45
# 9
#
# Output:
# Largest: 45
#
# ============================================================
#
# Complete:
# 1. The function / class below
# 2. The Main class below
#
# ============================================================

def largest_of_three(a, b, c):
    if(a>b and a>c):
        return a
    elif(b>a and b>c):
        return b
    else:
        return c
    # Return the largest of the three numbers.
    pass


class Main:
    def run(self):
        # Accept three integers, call largest_of_three, print the result.
        a=int(input())
        b=int(input())
        c=int(input())
        ans=largest_of_three(a,b,c);
        print(f"Largest:{ans}")
        pass


if __name__ == "__main__":
    Main().run()
