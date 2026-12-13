class Solution:
    def countConsistentStrings(self, allowed: str, words: List[str]) -> int:
        allowed_set = set(allowed)
        count = 0

        for i in words:
            is_valid = True
            for j in i:
                if j not in allowed_set:
                    is_valid = False
                    break
            if is_valid:
                count += 1
        return count