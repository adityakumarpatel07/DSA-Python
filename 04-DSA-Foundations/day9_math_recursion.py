# Day 9: Basic Math & Recursion (GeeksforGeeks Solutions)

# Problem 1: GCD of Two Numbers (Euclidean Algorithm - Recursive)
# Time Complexity: O(log(min(a, b))) | Space Complexity: O(log(min(a, b)))
class SolutionGCD:
    def gcd(self, a: int, b: int) -> int:
        if b == 0:
            return a
        return self.gcd(b, a % b)


# Problem 2: Print 1 to N Without Loop (Unwinding Phase)
# Time Complexity: O(N) | Space Complexity: O(N)
class SolutionPrint1ToN:
    def printTillN(self, n: int) -> None:
        if n == 0:
            return
        self.printTillN(n - 1)
        print(n, end=" ")


# Problem 3: Print N to 1 Without Loop (Winding Phase)
# Time Complexity: O(N) | Space Complexity: O(N)
class SolutionPrintNTo1:
    def printNos(self, n: int) -> None:
        if n == 0:
            return
        print(n, end=" ")
        self.printNos(n - 1)

# LeetCode #9: Palindrome Number
# Time Complexity: O(log10(x)) | Space Complexity: O(log10(x))
class SolutionPalindromeNumber:
    def isPalindrome(self, x: int) -> bool:
        x = str(x)
        return x == x[::-1]


# LeetCode #125: Valid Palindrome
# Time Complexity: O(N) | Space Complexity: O(N)
class SolutionValidPalindrome:
    def isPalindrome(self, s: str) -> bool:
        string = "".join(ch.lower() for ch in s if ch.isalnum())
        left, right = 0, len(string) - 1

        while left < right:
            if string[left] != string[right]:
                return False
            left += 1
            right -= 1

        return True