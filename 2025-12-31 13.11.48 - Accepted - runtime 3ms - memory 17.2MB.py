class Solution:
    def minimumFlips(self, n: int) -> int:
        s = bin(n)[2:]
        rev = s[::-1]
        # Count positions where s differs from rev
        return sum(1 for i in range(len(s)) if s[i] != rev[i])