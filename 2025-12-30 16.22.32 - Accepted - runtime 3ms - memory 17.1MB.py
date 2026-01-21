class Solution:
    def minimumFlips(self, n: int) -> int:
        s = bin(n)[2:]
        rev = s[::-1]
        return sum(s[i] != rev[i] for i in range(len(s)))