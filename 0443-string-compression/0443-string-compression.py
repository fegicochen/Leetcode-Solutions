class Solution:
    def compress(self, chars: List[str]) -> int:
        write, read = 0, 0

        while read < len(chars):
            char = chars[read]
            count = 0

            # count consec identical chars
            while read < len(chars) and chars[read] == char:
                read += 1
                count += 1

            # write the char to write pointer
            chars[write] = char
            write += 1

            # if count > 1, write each digit of count
            if count > 1:
                for d in str(count):
                    chars[write] = d
                    write += 1
            
        return write
        # Time: O(n), Space: O(1)



"""
["a","3","b","2","b","a","a"]
                  w
                      r

char = 'b'
count = 2
amt = '2'
chars[1:2]
"""
        