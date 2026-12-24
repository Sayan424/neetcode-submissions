from collections import Counter, defaultdict

class Solution:
    def countCharacters(self, words: List[str], chars: str) -> int:
        count = Counter(chars)
        res = 0

        for i in words:
            cur_word = defaultdict(int)
            good = True
            for j in i:
                cur_word[j] += 1
                if cur_word[j] > count[j]:
                    good = False
                    break
            if good:
                res += len(i)
        return res