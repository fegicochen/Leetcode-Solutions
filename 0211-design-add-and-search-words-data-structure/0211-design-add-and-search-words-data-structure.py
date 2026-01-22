class WordDictionary:

    def __init__(self):
        self.trie = {}
        

    def addWord(self, word: str) -> None:
        d = self.trie

        for c in word:
            if c not in d:
                d[c] = {}
            d = d[c]
        
        d['-'] = '-'
        # Time: O(l), Space: O(l)
        

    def search(self, word: str) -> bool:
        def dfs(index, current_dict):
            d = current_dict

            for i in range(index, len(word)):
                char = word[i]
                if char == '.':
                    for child in d:
                        if child != '-' and dfs(i + 1, d[child]):
                            return True
                    return False

                if char not in d:
                    return False
                
                d = d[char]
            
            return '-' in d
        
        return dfs(0, self.trie)
        # Time: O(n), Space: O(l)


# Your WordDictionary object will be instantiated and called as such:
# obj = WordDictionary()
# obj.addWord(word)
# param_2 = obj.search(word)