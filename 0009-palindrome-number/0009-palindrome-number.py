class Solution:
    def isPalindrome(self, x: int) -> bool:
        if x<0:
            return False
        string_num=str(x)
        left=0
        right=len(string_num)-1
        while left<right:
            if string_num[left] != string_num[right]:
                return False
            left+=1
            right-=1
        return True
         

        