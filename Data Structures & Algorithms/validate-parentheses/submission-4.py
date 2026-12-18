class Solution:
    def isValid(self, s: str) -> bool:
        stk = []
        d = { ")" : "(", "]" : "[", "}" : "{" }

        for i in s:
            if i in ('(','{',"["):
                stk.append(i)
            
            elif stk and d[i] == stk[-1]:
                stk.pop()
            else:
                return False
        
        return len(stk) == 0