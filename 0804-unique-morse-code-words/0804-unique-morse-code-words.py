from collections import defaultdict
class Solution:
    def uniqueMorseRepresentations(self, words: list[str]) -> int:
        transformations = defaultdict(int)
        morse_code = [".-","-...","-.-.","-..",".","..-.","--.","....","..",".---","-.-",".-..","--","-.","---",".--.","--.-",".-.","...","-","..-","...-",".--","-..-","-.--","--.."]

        for word in words:
            code = []
            for char in word:
                idx = ord(char) - ord('a')
                code.append(morse_code[idx])
            code_str = ''.join(code)
            transformations[code_str] += 1
        
        return len(transformations.keys())
        # Time: O(n * d), Space: O(n)
        