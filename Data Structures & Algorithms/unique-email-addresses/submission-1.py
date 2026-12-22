class Solution:
    def numUniqueEmails(self, emails: List[str]) -> int:
        x = "@neetcode.com"
        count = 0
        for i in emails:
            if x in i or "@neetcode.io" in i:
                if  "+" in i or "." in i:
                    count +=1
        return count