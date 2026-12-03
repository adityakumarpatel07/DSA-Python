name = input("Enter your name: ")
print("Hi",name,"Welcome to day 1 of learning python.")

# Problem: Sum of Series (1 to n)
# Platform: GeeksforGeeks
# Time Complexity: O(1) | Space Complexity: O(1)

class Solution:
    def findSum(self, n: int) -> int:
        return (n * (n + 1)) // 2

# Problem: Factorial of a Number
# Platform: GeeksforGeeks
# Time Complexity: O(N) | Space Complexity: O(1)

class Solution:
    def factorial(self, n: int) -> int:
        f = 1
        for i in range(n, 0, -1):
            f *= i
        return f

# Problem: GCD of Two Numbers
# Platform: GeeksforGeeks
# Time Complexity: O(max(a, b)) | Space Complexity: O(min(a, b))

def gcd(a, b):
    d = []
    if a > b:
        c = int(a / 2)
        for i in range(1, c + 1):
            if a % i == 0 and b % i == 0:
                d.append(i)
    elif a == b:
        return a
    else:
        c = int(b / 2)
        for i in range(1, c + 1):
            if a % i == 0 and b % i == 0:
                d.append(i)
    
    return d[-1]

# --- Revision Note (Optimal Approach: Euclidean Algorithm) ---
# Logic: Jab tak remainder (b) 0 na ho jaye, (a, b) ko (b, a % b) karte jao.
# Edge Case: Agar a = 5, b = 0 ho to answer 5 aana chahiye.
# Time Complexity: O(log(min(a, b))) | Space Complexity: O(1)
#
# def gcd_optimal(a, b):
#     while b != 0:
#         a, b = b, a % b
#     return a