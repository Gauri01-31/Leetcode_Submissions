class Solution:
    def maxStrength(self, nums: List[int]) -> int:
        product = []
        for i in nums:
            new = [i]
            for p in product:
                new.append(p*i)
            product.extend(new)
        return max(product)