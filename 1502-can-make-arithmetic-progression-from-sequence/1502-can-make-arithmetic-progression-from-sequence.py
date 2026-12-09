class Solution:
    def canMakeArithmeticProgression(self, arr: list[int]) -> bool:
        a = sorted(arr)
        diff = a[1] - a[0]
        
        for i in range(1, len(a) - 1):
            if a[i + 1] - a[i] != diff:
                return False
                
        return True