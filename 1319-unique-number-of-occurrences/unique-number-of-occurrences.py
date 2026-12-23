from collections import Counter
class Solution(object):
    def uniqueOccurrences(self, arr):
        counts = Counter(arr)
        frequencies = counts.values()
        return len(frequencies) == len(set(frequencies))
        