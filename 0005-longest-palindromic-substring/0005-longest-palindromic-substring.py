class Solution:
    def longestPalindrome(self, s: str) -> str:
        if  s == '':
            return ''
        start, end = 0,0    
           

        def Check (left,right):
            nonlocal start, end
            while left >= 0 and right <len(s) and s[left]==s[right]:
                left -=1
                right +=1
            # palindrome is s[left+1 : right]    
            if right - left -1 > end - start :
                start, end = left+1, right  



        for i in range(len(s)):
            Check(i,i)
            Check(i,i+1)
        return s[start : end]

