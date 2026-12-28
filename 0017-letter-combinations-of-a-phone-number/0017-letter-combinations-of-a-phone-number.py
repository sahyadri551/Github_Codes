class Solution:
    def letterCombinations(self, digits: str) -> list[str]:
        m={'2':'abc','3':'def','4':'ghi','5':'jkl','6':'mno','7':'pqrs','8':'tuv','9':'wxyz'}
        a=['']
        for i in digits:
            t=[]
            for j in a:
                for k in m[i]:
                    t.append(j+k)
            a=t
        return a
