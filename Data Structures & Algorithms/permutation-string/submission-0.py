class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        s1Set = defaultdict(int)
        for char in s1:
            s1Set[char] += 1
        
        l = 0
        r = l + len(s1) - 1
        s2Set = defaultdict(int)
        for char in s2[0: len(s1)]:
            s2Set[char] += 1
        if s1Set == s2Set:
            return True
        print(s1Set)
        while r < len(s2) - 1:
            s2Set[s2[l]] -= 1
            if s2Set[s2[l]] == 0:
                del s2Set[s2[l]]
            l += 1
            r += 1
            s2Set[s2[r]] += 1
            print(s2Set)
            if s1Set == s2Set:
                return True
        
        return False
