class Solution:
    def compress(self, chars: List[str]) -> int:
        write, read = 0, 0
        count = 1
        amt = ''
        while True:
            char = chars[read]
            read += 1
            while read < len(chars) and chars[read] == char:
                read += 1
                count += 1

            
            chars[write] = char
            if count > 1:
                amt = str(count)
                chars[write + 1 : write + 1 + len(amt)] = amt
            
            if read >= len(chars):
                return write + 1 + len(amt)

            write = write + 1 + len(amt)
            count = 1
            amt = ''



"""
["a","3","b","2","b","a","a"]
                  w
                      r

char = 'b'
count = 2
amt = '2'
chars[1:2]
"""
        