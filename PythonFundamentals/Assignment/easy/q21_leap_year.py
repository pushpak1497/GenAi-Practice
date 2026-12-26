# ============================================================
# Question 21 | Easy
# Topic: Conditions
# ============================================================
#
# Question:
# Accept a year and print Leap year if it is a leap year, otherwise print Not a leap year. A year is a leap year if it is divisible by 400, or divisible by 4 and not by 100.
#
# Input:
# 2024
#
# Output:
# Leap year
#
# ============================================================
#
# Complete:
# 1. The function / class below
# 2. The Main class below
#
# ============================================================

def is_leap_year(year):
    # Return True if year is a leap year, otherwise False.
    if(year%400==0 or(year%4==0 and year%100!=0)):
        return True
    else:
        return False
    pass


class Main:
    def run(self):
        # Accept a year, call is_leap_year, print the result.
        y=int(input())
        ans=is_leap_year(y)
        if ans:
            print("Leap year")
        else:
            print("False")
        pass


if __name__ == "__main__":
    Main().run()
