class Solution:
    def wordPattern(self, pattern: str, s: str) -> bool:
        word = s.split()
        patt_sig = [] #pattern.index(i) for i in pattern
        word_sig = [] #s.index(i) for i in word

        for i in pattern:
            patt_sig.append(pattern.index(i)) # ".index()" returns the index of the first appearance 

        for i in word:
            word_sig.append(word.index(i))

        return word_sig == patt_sig  # True