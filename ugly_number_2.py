'''
264 Ugly Number 2
https://leetcode.com/problems/ugly-number-ii/description/

An ugly number is a positive integer whose prime factors are limited to 2, 3, and 5. Given an integer n, return the nth ugly number.

Example 1:
Input: n = 10
Output: 12
Explanation: [1, 2, 3, 4, 5, 6, 8, 9, 10, 12] is the sequence of the first 10 ugly numbers.

Example 2:
Input: n = 1
Output: 1
Explanation: 1 has no prime factors, therefore all of its prime factors are limited to 2, 3, and 5.

Constraints:
1 <= n <= 1690

Solution:
Idea: Ugly parents make ugly babies !! :(
First 20 Ugly Numbers:
[1, 2, 3, 4, 5, 6, 8, 9, 10, 12, 15, 16, 18, 20, 24, 25, 27, 30, 32, 36]

Generation Tree (number assigned to earliest parent: left=x2, mid=x3, right=x5):
                      1
            /           |        \
           2            3         5
       /   |  \         / \        |
      4    6   10      9   15      25
    / | \  | \   \     /
   8 12 20 18 30  50  27
  / \  \
16  24  36
 |
32

1. Set and Min Heap
Start with 1 as the first ugly number and use a min-heap to always get the next smallest. Multiply the current ugly number by 2, 3, and 5 and add new numbers to the heap. Use a set to skip pushing duplicates to the heap. A number is a duplicate if it is already consumed by the heap.

and continue until the nth ugly number is reached.
https://youtu.be/fzGieY0mH2I?t=432 (generation of ugly nos. and the problems associated with the generation)
https://youtu.be/fzGieY0mH2I?t=582 (why set and heap? set fixes the duplicate problem, heap fixes the ordering problem)
https://youtu.be/1pj2a5bmziY?t=166  (explanation from Neet Code, until 5:36)
Time: O(N log N), Space: O(N) (size of heap), N=no. of ugly nos. generated (not the same as n)

2. Array traversal using three pointers
We start with the first ugly number as 1 and keep generating the next ones.
We multiply by 2, 3, and 5 and track the smallest new values using three pointers. Whichever value gets picked, we move its pointer forward and update that value.
https://youtu.be/fzGieY0mH2I?t=2105
Time: O(n), Space: O(1)

Hint: Use Ugly Number 2 formulations to solve similar problems such as happy number, beautiful number etc. involving prime factors.
'''
import heapq

def uglyNumber2_heap(n):
    primes = [2, 3, 5]
    h = set()
    h.add(1)
    heap = [1]
    heapq.heapify(heap)
    count = 0
    while count < n: # O(N)
        ugly_parent = heapq.heappop(heap) # parent, O(log M)
        for prime in primes:
            ugly_baby = prime*ugly_parent
            if ugly_baby not in h:
                h.add(ugly_baby)
                heapq.heappush(heap, ugly_baby)
        count += 1
    return ugly_parent

def uglyNumber2_iterative(n):
    result = [0]*n
    result[0] = 1
    p2, p3, p5 = 0, 0, 0
    n2, n3, n5 = 2, 3, 5

    for i in range(1, n):
        result[i] = m = min(n2, n3, n5)

        if m == n2:
            p2 += 1
        if m == n3:
            p3 += 1
        if m == n5:
            p5 += 1

        # Warning: Don't use elif since
        # if n2 and n3 are both min values, then we
        # need to increment both p2 and p3

        n2, n3, n5 = 2*result[p2], 3*result[p3], 5*result[p5]

    return result[n-1]


def run_tests():
    tests = [(10, 12), (1, 1)]
    for test in tests:
        n, ans = test[0], test[1]
        print(f"\nn = {n}")
        for method in ['heap', 'array-traversal']:
            if method == 'heap':
                ugly = uglyNumber2_heap(n)
            elif method == 'array-traversal':
                ugly = uglyNumber2_iterative(n)
            print(f"Method {method}: Ugly number = {ugly}")
            passed = (ans == ugly)
            assert passed == True, f"Test case failed"
            print(f"Pass: {passed}")
    print(f"\nDONE")

run_tests()