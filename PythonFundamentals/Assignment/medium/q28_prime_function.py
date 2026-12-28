# ============================================================
# Question 28 | Medium
# Topic: Functions and loops
# ============================================================
#
# Question:
# Write a function is_prime(n) that returns True if n is a prime number, otherwise False. Accept an integer and print Prime or Not prime.
#
# Input:
# 17
#
# Output:
# Prime
#
# ============================================================
#
# Complete:
# 1. The function / class below
# 2. The Main class below
#
# ============================================================

def is_prime(n):
    # Return True if n is prime, otherwise False.
    for i in range(2,n):
        if n%i==0:
            return False
    return True
    pass


class Main:
    def run(self):
        # Accept an integer, call is_prime, print Prime or Not prime.
        n=int(input())
        ans=is_prime(n)
        if ans:
            print("Prime")
        else:
            print("Not Prime")
        pass


if __name__ == "__main__":
    Main().run()
