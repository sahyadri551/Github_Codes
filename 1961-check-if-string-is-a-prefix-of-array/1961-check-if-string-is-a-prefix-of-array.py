class Solution:
    def isPrefixString(self, s: str, words: list[str]) -> bool:
        t=""
        for i in range(len(words)):
            t+=words[i]
            if t==s:
                return True
            if len(t)>len(s):
                return False
        return False
