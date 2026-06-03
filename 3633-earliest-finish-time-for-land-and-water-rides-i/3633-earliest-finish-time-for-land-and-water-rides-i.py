class Solution:
    def earliestFinishTime(self, landStartTime: List[int], landDuration: List[int], waterStartTime: List[int], waterDuration: List[int]) -> int:
        min_land_end = float('inf')
        min_water_end = float('inf')
        for i, v in enumerate(landStartTime):
            min_land_end = min(min_land_end, v + landDuration[i])

        for i, v in enumerate(waterStartTime):
            min_water_end = min(min_water_end, v + waterDuration[i])
        
        earliest = float('inf')

        # land start, water second
        for i in range(len(waterStartTime)):
            earliest = min(earliest, max(min_land_end, waterStartTime[i]) + waterDuration[i])
        
        # water start, land second
        for i in range(len(landStartTime)):
            earliest = min(earliest, max(min_water_end, landStartTime[i]) + landDuration[i])
        
        return earliest
        # Time: O(m + n), Space: O(1)