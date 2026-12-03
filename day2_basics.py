# Day 2: Conditionals, Loops & Strings (GeeksforGeeks Solutions)

# Problem 1: Reverse a String
# Time Complexity: O(N) | Space Complexity: O(N)
class Solution:
    def reverseString(self, s: str) -> str:
        return s[::-1]


# Problem 2: String Jumper (Print alternate characters)
# Time Complexity: O(N) | Space Complexity: O(1)
def stringJumper(s):
    for i in range(0, len(s), 2):
        print(s[i], end="")


# Problem 3: Remove Spaces from a String
# Time Complexity: O(N^2) due to string concatenation in loop | Space Complexity: O(N)
class SolutionRemoveSpaces:
    def removeSpaces(self, s):
        a = s.split(" ")
        b = ""
        for i in range(len(a)):
            b = b + a[i]
        return b

# Revision Note (Optimal O(N) Time):
# "".join(s.split(" ")) ek hi pass me list ke elements ko join kar deta hai.


# LeetCode #412: Fizz Buzz
# Time Complexity: O(N) | Space Complexity: O(1)
class SolutionFizzBuzz:
    def fizzBuzz(self, n: int) -> list[str]:
        a = []
        for i in range(1, n + 1):
            if i % 3 == 0 and i % 5 == 0:
                a.append("FizzBuzz")
            elif i % 3 == 0:
                a.append("Fizz")
            elif i % 5 == 0:
                a.append("Buzz")
            else:
                a.append(f"{i}")
        return a


# LeetCode #1108: Defanging an IP Address
# Time Complexity: O(N) | Space Complexity: O(N)
class SolutionDefangIP:
    def defangIPaddr(self, address: str) -> str:
        a = address.split(".")
        b = ""
        for i in range(len(a)):
            b = b + "[.]" + a[i]
        return b[3:]

# Revision Note (Shortcut): "[.]".join(address.split(".")) bhi same output deta hai.