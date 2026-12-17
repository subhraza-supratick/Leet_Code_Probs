class Solution:
    def isPalindrome(self, x: int) -> bool:
        # if x<0:
        #     return False
        # string_num=str(x)
        # left=0
        # right=len(string_num)-1
        # while left<right:
        #     if string_num[left] != string_num[right]:
        #         return False
        #     left+=1
        #     right-=1
        # return True
        if x < 0:
            return False
        original=x
        rev=0
        while x>0:
            rem=x%10
            rev=rev*10+rem
            x=x//10
        if original==rev:
            return True
        else:
            return False

         

        