class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        length = 0
        subString = []
        stringLength = len(s)
        index = 0
 
        while  index < stringLength :
            if s[index] in subString :
                idx = subString.index(s[index]) 
                subString =subString[idx+1:]
            else : 
                subString.append(s[index]) 
                index += 1  
                length = length if length >= len(subString) else len(subString)
         
        return length

        