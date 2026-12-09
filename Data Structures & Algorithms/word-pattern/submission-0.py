class Solution:
    def wordPattern(self, pattern: str, s: str) -> bool:
        words = s.split()

        pat_sig = [pattern.index(ch) for ch in pattern]  # [0, 1, 1, 0] /// ".index()" returns the first appearance index 
        word_sig = [words.index(w) for w in words]        # [0, 1, 1, 0] /// ".index()" returns the first appearance index

        return (pat_sig == word_sig)  # True