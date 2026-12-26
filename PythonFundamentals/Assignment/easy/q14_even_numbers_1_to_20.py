# ============================================================
# Question 14 | Easy
# Topic: Loops and conditions
# ============================================================
#
# Question:
# Print all even numbers from 1 to 20, one number per line.
#
# Input:
# No input required.
#
# Output:
# 2
# 4
# 6
# 8
# 10
# 12
# 14
# 16
# 18
# 20
#
# ============================================================
#
# Complete:
# 1. The function / class below
# 2. The Main class below
#
# ============================================================

def print_even_numbers():
    # Print even numbers from 1 to 20, one per line.
    for i in range(1,21):
        if(i%2==0):
            print(i)
    pass


class Main:
    def run(self):
        # Call print_even_numbers.
        print_even_numbers()
        pass


if __name__ == "__main__":
    Main().run()
