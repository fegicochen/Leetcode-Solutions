class Solution:
    def earliestFinishTime(self, landStartTime: List[int], landDuration: List[int], waterStartTime: List[int], waterDuration: List[int]) -> int:
        # 1. Find the absolute earliest time you can finish ANY land ride
        min_land_end = float('inf')
        for i in range(len(landStartTime)):
            min_land_end = min(min_land_end, landStartTime[i] + landDuration[i])
            
        # 2. Find the absolute earliest time you can finish ANY water ride
        min_water_end = float('inf')
        for i in range(len(waterStartTime)):
            min_water_end = min(min_water_end, waterStartTime[i] + waterDuration[i])

        earliest = float('inf')

        # 3. Test doing our best Land ride first, followed by each Water ride
        for j in range(len(waterStartTime)):
            # We wait if the water ride isn't open yet, otherwise we start immediately
            finish_time = max(min_land_end, waterStartTime[j]) + waterDuration[j]
            earliest = min(earliest, finish_time)

        # 4. Test doing our best Water ride first, followed by each Land ride
        for i in range(len(landStartTime)):
            finish_time = max(min_water_end, landStartTime[i]) + landDuration[i]
            earliest = min(earliest, finish_time)

        return earliest
        