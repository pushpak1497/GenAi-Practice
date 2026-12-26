# ============================================================
# Question 03 | Easy
# Topic: Type conversion
# ============================================================
#
# Question:
# Accept a number as a string, convert it to an integer, then print the integer and its type.
#
# Input:
# 42
#
# Output:
# The number is 42
# Type: <class 'int'>
#
# ============================================================
#
# Complete:
# 1. The function / class below
# 2. The Main class below
#
# ============================================================

def convert_to_int(value):
    # Convert the string value to int and return it.
    return int(value);
    pass


class Main:
    def run(self):
        # Accept input, call convert_to_int, print the number and its type.
        a=input();
        result=convert_to_int(a);
        print(f"The number is {result}")
        print(f"Type: {type(result)}");
        pass


if __name__ == "__main__":
    Main().run()
