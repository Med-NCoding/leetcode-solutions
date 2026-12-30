class Solution:
    def maximumWealth(self, accounts: list[list[int]]) -> int:
        total = 0
        maximum = 0
        for x in accounts:
            total = 0
            for y in x:
                total += y
            maximum = max(total, maximum)
        return maximum