class Solution:
    def decodeString(self, s: str) -> str:
        stack = []
        auxNum = 0
        auxText = ""

        for ch in s:
            if ch.isdigit():
                auxNum = auxNum * 10 + int(ch)
            elif ch == "[":
                stack.append((auxText, auxNum))
                auxText = ""
                auxNum = 0
            elif ch == "]":
                prev_text, k = stack.pop()
                auxText = prev_text + k * auxText
            else:
                auxText += ch
        
        return auxText
            
