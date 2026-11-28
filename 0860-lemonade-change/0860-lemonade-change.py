class Solution:
    def lemonadeChange(self, bills: list[int]) -> bool:
        fives = 0
        tens = 0

        for bill in bills:
            if bill == 5:
                fives += 1

            elif bill == 10:
                if fives == 0:
                    return False
                fives -= 1
                tens += 1

            elif bill == 20:
                if tens > 0:
                    tens -= 1
                    if fives > 0:
                        fives -= 1
                    else:
                        return False
                else:
                    if fives >= 3:
                        fives -= 3
                    else:
                        return False
        
        return True
        # Time: O(n), Space: O(1)

"""
fives = 0
tens = 0

if bill == 10:
    if fives == 0:
        return False
    fives -= 1
    tens += 1

if bill == 20:
    if tens > 0:
        tens -= 1
        if fives > 0:
            fives -= 1
        else:
            return False
    else:
        if fives >= 3:
            fives -= 3
        else:
            return False
        

[5,5,5,10,20]
           ^

fives = 2
tens = 1



"""
        