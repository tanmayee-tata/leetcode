class Solution:
    def isPalindrome(self, x: int) -> bool:
        #hello
        x=str(x)
        return True if x == x[::-1] else False