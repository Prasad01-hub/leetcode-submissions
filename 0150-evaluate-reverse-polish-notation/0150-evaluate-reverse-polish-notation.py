class Solution:
    def evalRPN(self, tokens: list[str]) -> int:
        s=[]
        for t in tokens:
            if t in "+-*/":
                b,a =s.pop(),s.pop()
                if t=="+":
                    s.append(a+b)
                elif t=="-":
                    s.append(a-b)
                elif t=="*":
                    s.append(a*b)
                elif t=="/":
                    s.append(int(float(a)/b))
            else:
                s.append(int(t))
        return s[-1]