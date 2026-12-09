class Solution:
    def wordBreak(self, s: str, wordDict: List[str]) -> List[str]:
        word_dict = set(wordDict)
        def backtrack(i):
            if i == len(s):
                res.append(" ".join(cur))
                return
            
            for j in range(i, len(s)):
                word = s[i : j + 1]
                if word in word_dict:
                    cur.append(word)
                    backtrack(j + 1)
                    cur.pop()
        
        res = []
        cur = []
        backtrack(0)
        return res