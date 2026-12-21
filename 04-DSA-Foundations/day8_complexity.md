# Day 8: Time & Space Complexity (Big-O Notation)

## 1. Big-O Growth Order (Fastest → Slowest)
`O(1) < O(log N) < O(N) < O(N log N) < O(N^2) < O(2^N) < O(N!)`

- **O(1) — Constant:** Direct access (e.g., `arr[0]`, `dict` / `set` lookup, math formulas)
- **O(log N) — Logarithmic:** Input har step me half hota hai (e.g., Binary Search, `while 2**i <= n`)
- **O(N) — Linear:** Single loop over input (e.g., finding max, frequency map)
- **O(N log N) — Linearithmic:** Efficient sorting (e.g., Python `sort()` / Timsort)
- **O(N^2) — Quadratic:** Nested loops (e.g., checking all pairs)
- **O(2^N) — Exponential:** Naive recursion branching twice (e.g., basic Fibonacci)

---

## 2. Constraints Cheat Sheet (1 Second ≈ 10^8 Operations)
| Input Size (N) | Safe Time Complexity |
| :--- | :--- |
| `N <= 20` | `O(2^N)` (Recursion / Backtracking) |
| `N <= 10^3` | `O(N^2)` (Nested loops allowed) |
| `N <= 10^5` | `O(N log N)` or `O(N)` (Sorting / Hashing / Two Pointers) |
| `N <= 10^6` | `O(N)` (Single pass) |
| `N >= 10^9` | `O(log N)` or `O(1)` (Binary Search / Math / Bitwise) |

---

## 3. My Week 1 Solutions — Complexity Review
| Problem | Approach Used | Time Complexity | Space Complexity | Notes |
| :--- | :--- | :--- | :--- | :--- |
| **Reverse String (GFG)** | Slicing `s[::-1]` | `O(N)` | `O(N)` | Nayi string banata hai |
| **Remove Spaces (GFG)** | Loop `b = b + a[i]` | `O(N^2)` | `O(N)` | Optimal: `"".join(a)` → `O(N)` |
| **Largest Element (GFG)** | Single loop scan | `O(N)` | `O(1)` | Sirf 1 variable `largest` |
| **Array Subset (GFG)** | Frequency `dict` | `O(N + M)` | `O(M)` | Duplicates accurately handle karta hai |
| **Good Pairs (#1512)** | Single-pass `dict` | `O(N)` | `O(N)` | Nested loop `O(N^2)` avoid kiya |
| **Prime Number (GFG)** | Loop till `sqrt(N)` | `O(sqrt(N))` | `O(1)` | `n <= 1` edge case handled |
| **Fibonacci (#509)** | Basic recursion | `O(2^N)` | `O(N)` | Stack space `O(N)`; optimal loop → `O(N)` |
| **Power of Two (#231)** | `while 2**i <= n` | `O(log N)` | `O(1)` | Bitwise trick → `O(1)` |
#stnarsntsr ntpst srntu