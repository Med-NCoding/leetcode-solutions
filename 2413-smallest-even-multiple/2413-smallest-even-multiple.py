class Solution:
    def smallestEvenMultiple(self, n: int) -> int:

        smallest = 0

        if (n % 2 == 0):
            smallest = n
        else:
                smallest = n * 2

        return smallest