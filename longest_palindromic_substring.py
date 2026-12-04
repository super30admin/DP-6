'''
5 Longest Palindromic Substring (LPS)
https://leetcode.com/problems/longest-palindromic-substring/description/

Given a string s, return the LPS in s.

Example 1:
Input: s = "babad"
Output: "bab"
Explanation: "aba" is also a valid answer.

Example 2:
Input: s = "cbbd"
Output: "bb"

Constraints:
1 <= s.length <= 1000
s consist of only digits and English letters.

1. DP bottom-up (gap strategy)
This is no different from the DP non-gap approach. The only difference is the way we fill the DP matrix. We fill the lower or upper triangle of the DP matrix. First, fill the main diagonal, then we fill the sub diagonals.
If the target is to fill the lower triangle, we fill diagonal below the main diagonal. If the target is to fill the upper triangle, we fill diagonal above the main diagonal.

Define dp[start][end] = substring s[start...end] a palindrome or not (bool)
where start = start index of substring, end = end index of substring,
0<=start<=N-1, 0<=end<=N-1
Thus start indices are in rows, end indices are in columns.

In the gap strategy, we fill the dp by the lengths of the substrings.
a) length 1 substrings are always palindromes.
Hence, dp[start][end]=1, where start=end, 0<=start<=N-1
Since start=end, the main diagonal is filled first.

b) length 2 substrings are palindromes only if first char == second char
For eg, s = 'ab'. s is a palindrome only if s[0] == s[1]
Hence, if s[start] == s[end]:  # end = start + 1
          dp[start][end] = True

c) length K (2 < K <= N) strings are palindromes if
  a) s[start] == s[end] and
  b) s[start+1,...,end-1] = dp[start+1][end-1] is True
Hence, if s[start] == s[end] and dp[start+1][end-1]:
          dp[start][end] = True (end = start + K -1)

Time: O(N^2), Space: O(N^2)
https://youtu.be/znYmAPNhPxw?t=1897 (fill lower triangle, fill columns from i to 0)
https://youtu.be/HgTVjpgRTIk?t=314 (fill lower triangle, fill columns from 0 to i)
https://youtu.be/UflHuQj6MVA?t=184 (fill upper triangle, fill subdiagonals)


2. Iterative (expand around the middle)
Consider a middle element positioned at the center of a string with both left and right pointers pointing to the mid element. We then move the left pointer by 1 step to the left and the right pointer by one step to the right. If both the left and right characters match, it becomes a 3 length palindrome. We
keep expanding (left--, right++) until the left and right characters do not match. We record the max length of the substring that formed a valid palindrome.

There are two possible cases
a) to find odd-length palindromes, the middle element is a single element
b) to find even-length palindromes, there are two middle elements (mid, mid + 1)

Thus, we need to consider both the odd and even cases. We record the max len of palindrome discovered in both odd and even cases. The final longest palindrome = max (odd len palindrome, even len palindrome)

We consider every element in the string as a potential middle element s[0,...,N-1] and execute the two expansions (case a and b). We discover the longest palindrome for each middle element and update if we discover a new palindrome that is longer than all previously discovered palindromes.

The advantage of this approach (over DP) is that takes O(1) space (DP takes
O(N^2) space)

Time: O(N^2), Space: O(1)
https://youtu.be/HgTVjpgRTIk?t=1733 (lecture)
https://www.youtube.com/watch?v=0CKUjDcUYYA


'''
def mprint(matrix):
    print('\n'.join(['\t'.join([str(cell) for cell in row]) for row in matrix]))

def longestPalindrome_dp_gap_2d(s: str) -> str:
    ''' Time: O(N^2), Space: O(N^2) '''
    if not s:
        return s, []
    N = len(s)
    max_len = 1
    lps = s[0]
    dp = [[False]*N for _ in range(N)]

    # substring starts at start index and ends at end index
    for end in range(N): # O(N)
        for start in range(end, -1, -1): # O(N)
            # start from 0 to i is also ok: for start in range(end+1)
            if s[start] == s[end]:
                ln = end - start + 1
                if ln == 1: # len-1 substring always palindrom
                    dp[end][start] = True
                elif ln == 2: # len-2 substrings
                    dp[end][start] = True
                else:
                    # ln > 2: get the dp result of the substring between start
                    # and end index.
                    # e.g. s=dcbabce. If start=1 (c), end=5(c),
                    # the substring between start and end is "bab"
                    dp[end][start] = dp[end-1][start+1]

                if dp[end][start] == True and ln >= max_len:
                    max_len = ln
                    lps = s[start:end+1]
            else:
                dp[end][start] = False
    return lps, dp

def longestPalindrome_dp_gap_1d(s: str) -> str:
    ''' Time: O(N^2), Space: O(N) '''
    if not s:
        return s, []
    N = len(s)
    max_len = 1
    lps = s[0]
    dp = [[False]*N for _ in range(N)]

    # substring starts at start index and ends at end index
    for end in range(N): # O(N)
        diaguprt = False
        for start in range(end, -1, -1): # O(N)
            tmp = dp[start] # save in tmp before overriding
            if s[start] == s[end]:
                ln = end - start + 1
                if ln == 1: # len-1 substring always palindrom
                    dp[start] = True
                elif ln == 2: # len-2 substrings
                    dp[start] = True
                else:
                    # ln > 2: get the dp result of the substring between start
                    # and end index.
                    # e.g. s=dcbabce. If start=1 (c), end=5(c),
                    # the substring between start and end is "bab"
                    dp[start] = diaguprt

                if dp[start] == True and ln >= max_len:
                    max_len = ln
                    lps = s[start:end+1]
            else:
                dp[start] = False

            diaguprt = tmp # tmp becomes diaguprt in the iteration
    return lps, dp


def longestPalindrome_iterative(s: str) -> str:
    ''' Time: O(N^2), Space: O(1) '''
    def expand(start, end):
        nonlocal result, max_ln
        while start >= 0 and end < N:
            if s[start] == s[end]:
                start -= 1
                end += 1
            else:
                break
        start += 1
        end -= 1
        ln = end - start + 1
        if ln < max_ln:
            return
        else:
            max_ln = ln
            result = s[start:end+1]
            #print(f"substring = {result}")
        return

    N = len(s)
    if N == 0:
        return ""
    if N == 1:
        return s

    result = ""
    max_ln = 0
    for mid in range(N):
        #print(f"mid = {mid}")
        # odd-length palindromes: single middle element
        expand(mid, mid)
        # even-length palindromes: two middle elements
        expand(mid, mid+1)
    return result


def run_tests():
    tests = [("babab", "babab"),
             ("cbbd", "bb"),
             ("aaaabbaa", "aabbaa"),
             ("cbcbabcbd", "bcbabcb"),
             ("a", "a"),
             ("ab", "b"), # ans = either of "a" or "b"
             ("abc", "c"), # ans = either "a" or "b" or "c"
             ("", ""),
    ]
    for test in tests:
        s, ans = test[0], test[1]
        print(f"------- Test Case -------")
        print(f"s = {s}")
        for method in ['dp-gap_2d', 'dp-gap_1d', 'iterative']:
            if method == 'dp':
                lps, dp = longestPalindrome_dp(s)
                print(f"DP matrix:")
                mprint(dp)
            elif method == 'dp-gap_2d':
                lps, dp = longestPalindrome_dp_gap_2d(s)
                print(f"DP matrix:")
                mprint(dp)
            elif method == 'dp-gap_1d':
                lps, dp = longestPalindrome_dp_gap_1d(s)
                print(f"Last row of DP matrix:")
                print(dp)
            elif method == 'iterative':
                lps = longestPalindrome_iterative(s)
            print(f"Method {method}: Longest Palindrome Substring: {lps}")
            passed = (ans == lps)
            assert passed == True, f"Test case failed"
            print(f"Pass: {passed}")
    print(f"\nDONE")

run_tests()