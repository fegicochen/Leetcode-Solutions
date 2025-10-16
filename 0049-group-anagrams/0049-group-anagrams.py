class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        anagrams = {}
        for word in strs:
            sorted_word = "".join(sorted(word))
            if sorted_word not in anagrams:
                anagrams[sorted_word] = [word]
            else:
                anagrams[sorted_word].append(word)
        res = []
        for anagram in anagrams.values():
            res.append(anagram)
        return res

        # Time: O(n * k log k), Space: O(n * k)



        """
Input: strs = ["eat","tea","tan","ate","nat","bat"]

Output: [["bat"],["nat","tan"],["ate","eat","tea"]]

aet

counter = {aet: ['eat','tea','ate'],ant:['tan','nat'],abt:['bat]}



        """


        