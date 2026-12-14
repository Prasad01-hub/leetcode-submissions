class Solution:
    def bitwiseComplement(self, n: int) -> int:
        x = bin(n)[2:]
        
        return 2**(len(x))-n-1