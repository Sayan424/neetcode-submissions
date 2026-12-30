class Solution:
    def commonChars(self, words: list[str]) -> list[str]:
        ans = []
        for ch in set(words[0]):
            low = len(words[0])
            for word in words:
                c = word.count(ch)
                if c < low:
                    low = c
                    if c == 0:
                        break          # not in this word, so skip the rest
            ans += [ch] * low
        return ans