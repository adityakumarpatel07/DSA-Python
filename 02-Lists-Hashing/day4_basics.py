# Day 4: Dictionaries, Sets & Comprehensions (GeeksforGeeks Solutions)

# Problem 1: Array Subset of Another Array (Handles Duplicates)
# Time Complexity: O(N + M) | Space Complexity: O(M)
class SolutionArraySubset:
    def isArrayPresent(self, a, b):
        freq = {}
        for x in b:
            freq[x] = freq.get(x, 0) + 1
        
        for x in a:
            if x in freq and freq[x] > 0:
                freq[x] -= 1
        
        for v in freq.values():
            if v > 0:
                return False
                
        return True


# Problem 2: Remove Duplicates from Unsorted/Sorted Array (Preserving Order)
# Time Complexity: O(N) | Space Complexity: O(N)
class SolutionRemoveDuplicate:
    def removeDuplicate(self, arr):
        seen = {}
        result = []
        for x in arr:
            if x not in seen:
                seen[x] = True
                result.append(x)
        return result


# Problem 3: Count Distinct Elements
# Time Complexity: O(N) | Space Complexity: O(N)
class SolutionCountDistinct:
    def countDistinct(self, arr: list[int]) -> int:
        seen = {}
        result = []
        
        for x in arr:
            if x not in seen:
                seen[x] = True
                result.append(x)
        
        return len(result)
        # Revision Tip: Seedha `return len(seen)` bhi likh sakte hain (bina result list ke).


# LeetCode #1512: Number of Good Pairs
# Time Complexity: O(N) | Space Complexity: O(N)
class SolutionGoodPairs:
    def numIdenticalPairs(self, nums: list[int]) -> int:
        freq = {}
        pairs = 0

        for x in nums:
            pairs += freq.get(x, 0)
            freq[x] = freq.get(x, 0) + 1
        return pairs


# LeetCode #771: Jewels and Stones
# Time Complexity: O(J + S) | Space Complexity: O(J)
class SolutionJewelsInStones:
    def numJewelsInStones(self, jewels: str, stones: str) -> int:
        jewel_set = set()

        for s in jewels:
            jewel_set.add(s)
        
        count = 0
        for s in stones:
            if s in jewel_set:
                count += 1
        
        return count