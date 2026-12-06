# Day 5: Functions (*args, **kwargs), Lambda & Exception Handling

# 1. *args (Variable Positional Arguments)
def total_sum(*args):
    s = 0
    for x in args:
        s += x
    return s

print(total_sum(10, 20, 30, 55, 33))


# 2. **kwargs (Variable Keyword Arguments)
def student_info(**kwargs):
    for k, v in kwargs.items():
        print(f"{k}: {v}")

student_info(Name="Aditya", Branch="AIML", Semester=5)


# 3. Lambda Functions
squares = lambda x: x * x
print(squares(4))

pairs = [(1, 5), (2, 1), (3, 3)]
pairs.sort(key=lambda x: x[1])
print(pairs)


# 4. Exception Handling (try-except)
try:
    nums = int(input("Enter value: "))
    print(10 / nums)
except ValueError:
    print("Error: Number ke sthan par text daal diya gaya hai!")
except ZeroDivisionError:
    print("Error: Zero se divide nahin kar sakte!")


# Problem 1: Prime Number (GFG)
# Time Complexity: O(sqrt(N)) | Space Complexity: O(1)
class SolutionPrime:
    def isPrime(self, n: int) -> bool:
        if n <= 1:
            return False
        for i in range(2, int(n**0.5) + 1):
            if n % i == 0:
                return False
        return True


# Problem 2: First N Fibonacci Numbers (GFG - Recursive Approach)
# Time Complexity: O(N) | Space Complexity: O(N)
class SolutionFibonacci:
    def fibonacciNumbers(self, n: int) -> list[int]:
        if n == 1:
            return [0]
        if n == 2:
            return [0, 1]
        
        ans = self.fibonacciNumbers(n - 1)
        ans.append(ans[-1] + ans[-2])
        return ans


# LeetCode #509: Fibonacci Number
# Time Complexity: O(2^N) | Space Complexity: O(N)
class SolutionFib:
    def fib(self, n: int) -> int:
        if n <= 1:
            return n
        return self.fib(n - 1) + self.fib(n - 2)


# LeetCode #231: Power of Two
# Time Complexity: O(log N) | Space Complexity: O(1)
class SolutionPowerOfTwo:
    def isPowerOfTwo(self, n: int) -> bool:
        if n <= 0:
            return False
            
        i = 0
        while 2**i <= n:
            if 2**i == n:
                return True
            i += 1
            
        return False