from collections import Counter
import heapq
class Solution:
    def topKFrequent(self, words: List[str], k: int) -> List[str]:
        Freqs = collections.Counter(words)
        return heapq.nsmallest(k, Freqs,
            key=lambda word:(~Freqs[word], word)
        )

"""
[-2,i, -2]
Input: words = ["i","love","leetcode","i","love","coding"], k = 2
Output: ["i","love"]

count = {"i":2, "love":2, "leetcode":1, "coding":1} n
min_heap = [(2,'i'),(2,'love')]

[(1, 'day'), (2, 'sunny'), (3, 'is'), (4, 'the')]

"""
        