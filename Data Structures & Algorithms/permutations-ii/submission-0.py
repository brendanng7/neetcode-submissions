class Solution:
    def permuteUnique(self, nums: List[int]) -> List[List[int]]:
        nums.sort()
        res = []

        def backtrack(currPerm, remaining):
            if len(remaining) == 0:
                res.append(currPerm)
            else:
                for i in range(len(remaining)):
                    if i > 0 and remaining[i] == remaining[i-1]:
                        continue
                    newCurrPerm = currPerm.copy()
                    newCurrPerm.append(remaining[i])
                    newRemaining = remaining.copy()
                    newRemaining.pop(i)
                    backtrack(newCurrPerm, newRemaining)
        backtrack([], nums)
        return res
