# ============================================================
# Question 10 | Easy
# Topic: Operators and conditions
# ============================================================
#
# Question:
# Accept two numbers and an operator (+, -, *, /). Print the result of the operation.
#
# Input:
# 10
# 4
# *
#
# Output:
# 40
#
# ============================================================
#
# Complete:
# 1. The function / class below
# 2. The Main class below
#
# ============================================================

def calculate(a, b, operator):
    # Return the result of a operator b.
    match operator:
        case '+':
            return a+b
        case '-':
            return a-b
        case '*':
            return a*b
        case '/':
            return a/b
    pass


class Main:
    def run(self):
        # Accept two numbers and an operator, call calculate, print the result.
        a=int(input())
        b=int(input())
        o=input()
        ans=calculate(a,b,o)
        print(ans)
        pass


if __name__ == "__main__":
    Main().run()
