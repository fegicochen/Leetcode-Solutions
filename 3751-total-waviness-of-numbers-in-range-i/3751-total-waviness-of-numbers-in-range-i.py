from functools import cache

class Solution:
    def totalWaviness(self, num1: int, num2: int) -> int:
        def solve(limit: int) -> int:
            if limit < 100:
                return 0
            
            s = str(limit)
            n = len(s)
            
            # The DP function returns a tuple: 
            # (number_of_valid_suffixes, total_waviness_accumulated)
            @cache
            def dp(i: int, p1: int, p2: int, is_tight: bool, is_lz: bool):
                # Base case: We successfully built a number
                if i == n:
                    return 1, 0 
                
                # If tight, we can only go up to the digit in the limit string.
                # Otherwise, we can use any digit up to 9.
                upper = int(s[i]) if is_tight else 9
                
                total_count = 0
                total_wave = 0
                
                for d in range(upper + 1):
                    new_tight = is_tight and (d == upper)
                    new_lz = is_lz and (d == 0)
                    
                    # If we are still placing leading zeros, we don't track previous digits
                    new_p1 = -1 if new_lz else d
                    new_p2 = -1 if new_lz else p1
                    
                    # Check if placing 'd' creates a local peak or valley
                    is_wave = 0
                    if not new_lz and p1 != -1 and p2 != -1:
                        if (p1 < p2 and p1 < d) or (p1 > p2 and p1 > d):
                            is_wave = 1
                            
                    # Recurse to get the count and waves from the remaining digits
                    count, waves = dp(i + 1, new_p1, new_p2, new_tight, new_lz)
                    
                    # Accumulate results
                    total_count += count
                    # Total waves is the waves found downstream PLUS the current wave 
                    # multiplied by how many valid suffixes we can attach it to.
                    total_wave += waves + (is_wave * count)
                    
                return total_count, total_wave
            
            # We only care about the total waves (index 1 of the tuple)
            return dp(0, -1, -1, True, True)[1]
        
        return solve(num2) - solve(num1 - 1)