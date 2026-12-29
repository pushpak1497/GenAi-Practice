# ============================================================
# Question 38 | Hard
# Topic: HTTP APIs
# ============================================================
#
# Question:
# Send a GET request to https://jsonplaceholder.typicode.com/users/1 using the requests package. Print the HTTP status code and the user's name from the JSON response.
#
# Input:
# No input required.
#
# Output:
# Status: 200
# Name: Leanne Graham
#
# ============================================================
#
# Complete:
# 1. The function / class below
# 2. The Main class below
#
# ============================================================
import requests
def fetch_user(url):
    # Send a GET request and return the response.
    response=requests.get(url)
    return response
    pass


class Main:
    def run(self):
        # Call fetch_user, print the status code and the user's name.
        url="https://jsonplaceholder.typicode.com/users/1"
        ans=fetch_user(url)
        print(f"Status: {ans.status_code}")
        ans=ans.json()
        print(f"Name: {ans["name"]}")
        pass


if __name__ == "__main__":
    Main().run()
