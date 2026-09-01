"""
questions:
1) what if there is only 1 element in list? at least 2 given
2) can it contain duplicates? if duplicate is it just 0 time diff? yes 0
3) wrap around midnight if 23:59 to 0:00 is it just 1 minute? yes 1 minute
4) so in a day theres 60*24 minutes = 1440 minutes if len(timePoints) > 1440 can we return 0? yes
5) is every input guaranteed to be valid input like '00:00' to '23:59' and wont be outside the range?

approach 1:
sorting approach: Time: O(n log n), Space: O(n)
convert each entry into minutes so 13:30 = 13 * 60 + 30. sort array and compare adj elements. compare time[-1] and time[0] + 1440.

approach 2:
bucket approach: Time: O(n), Space: O(1)
if length of list > 1440 return 0.
make a list of 1440 buckets. go thru list convert to minutes fill in times. after filled in, check gaps to see minimal gap between buckets.
"""
class Solution:
    def findMinDifference(self, timePoints: List[str]) -> int:
        def stringToMinutes(string):
            hours = int(string[0:2])
            minutes = int(string[3:5])

            return hours * 60 + minutes

        if len(timePoints) > 1440:
            return 0
        
        minutes = [False] * 1440 # indices 0 to 1439
        for t in timePoints:
            minute = stringToMinutes(t)
            if minutes[minute] == True:
                return 0
            minutes[minute] = True
        
        best = float('inf')
        prev_true = None
        first_true = None
        for i, v in enumerate(minutes):
            if v == True:
                if prev_true == None:
                    prev_true = i
                    first_true = i
                    continue

                diff = i - prev_true
                best = min(best, diff)
                prev_true = i
        
        wrap = (first_true + 1440) - prev_true
        best = min(wrap, best)

        return best
        # Time: O(n), Space: O(1)
"""
True False True False False
0    1      2

"""
