class Solution:
    def maximumWealth(self, accounts: List[List[int]]) -> int:
        maximum = 0

        for row in accounts:
            total = sum(row)
            maximum = max(maximum, total)

        return maximum