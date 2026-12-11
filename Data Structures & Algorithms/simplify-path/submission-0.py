class Solution:
    def simplifyPath(self, path: str) -> str:

        stack = []

        for word in path.split("/"):

            if word in ("", "."):
                print("Entre")
                print(word)
                continue 
            
            elif word == "..":
                if stack:
                    stack.pop()
            else:
                stack.append(word)

        
        return "/" + "/".join(stack)
        