class Solution:
    def appendCharacters(self, s: str, t: str) -> int:
        left, right = 0, 0
        last_idx = -1
        
        while left < len(s):

            if right < len(t) and s[left] == t[right]:
                last_idx = right
                left += 1
                right += 1
                continue

            left += 1

        if last_idx == len(t) - 1:
            return 0

        return (len(t) - last_idx) - 1

            


        