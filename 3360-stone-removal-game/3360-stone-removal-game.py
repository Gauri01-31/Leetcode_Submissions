class Solution:
    def canAliceWin(self, n: int) -> bool:
        out =10
        alice = True
        while out > 0 and n>= out:
            n -= out
            out -=1 
            alice = not alice
        return not alice