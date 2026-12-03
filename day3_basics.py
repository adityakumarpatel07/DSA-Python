# Day 3: Lists & Tuples (GeeksforGeeks Solutions)

# Problem 1: Largest Element in Array
# Time Complexity: O(N) | Space Complexity: O(1)
class SolutionLargest:
    def largest(self, arr):
        largest = arr[0]
        for i in range(len(arr)):
            if arr[i] > largest:
                largest = arr[i]
        return largest


# Problem 2: Rotate Array by One (Clockwise)
# Time Complexity: O(N) | Space Complexity: O(1)
class SolutionRotate:
    def rotate(self, arr: list[int]) -> None:
        a = arr[-1]
        for i in range(len(arr) - 1, 0, -1):
            arr[i] = arr[i - 1]
        arr[0] = a


# Problem 3: Sum of Array
# Time Complexity: O(N) | Space Complexity: O(1)
class SolutionSum:
    def arraySum(self, arr):
        a = 0
        for i in arr:
            a += i
        return a


# LeetCode #1929: Concatenation of Array
# Time Complexity: O(N) | Space Complexity: O(N)
class SolutionConcatenation:
    def getConcatenation(self, nums: list[int]) -> list[int]:
        n = len(nums)
        ans = [0] * (2 * n)
        for i in range(n):
            ans[i] = nums[i]
            ans[i + n] = nums[i]
        return ans


# LeetCode #1480: Running Sum of 1d Array
# Time Complexity: O(N) | Space Complexity: O(N)
class SolutionRunningSum:
    def runningSum(self, nums: list[int]) -> list[int]:
        a = []
        b = 0
        for i in range(len(nums)):
            b += nums[i]
            a.append(b)
        return a