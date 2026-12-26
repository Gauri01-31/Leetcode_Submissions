class Solution:
    def toggleLightBulbs(self, bulbs: list[int]) -> list[int]:
        bulbs.sort()
        res = []
        for i in bulbs:
            if res and res[-1]==i:
                res.pop()
            else:
                res.append(i)
        return res