class Solution:
    def uniqueMorseRepresentations(self, words: list[str]) -> int:
        transformations = set()
        morse_code = [".-","-...","-.-.","-..",".","..-.","--.","....","..",".---","-.-",".-..","--","-.","---",".--.","--.-",".-.","...","-","..-","...-",".--","-..-","-.--","--.."]

        for word in words:
            code = []
            for char in word:
                idx = ord(char) - ord('a')
                code.append(morse_code[idx])
            code_str = ''.join(code)
            transformations.add(code_str)
        
        return len(transformations)
        # Time: O(n * d), Space: O(n)
        