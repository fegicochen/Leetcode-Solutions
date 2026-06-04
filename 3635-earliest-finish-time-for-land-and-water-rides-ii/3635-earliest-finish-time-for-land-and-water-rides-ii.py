class Solution:
    def earliestFinishTime(self, landStartTime: List[int], landDuration: List[int], waterStartTime: List[int], waterDuration: List[int]) -> int:
        earliest_land_finish = float('inf')
        earliest_water_finish = float('inf')

        for i in range(len(landStartTime)):
            time_end = landStartTime[i] + landDuration[i]
            earliest_land_finish = min(earliest_land_finish, time_end)
        
        for i in range(len(waterStartTime)):
            time_end = waterStartTime[i] + waterDuration[i]
            earliest_water_finish = min(earliest_water_finish, time_end)
        
        earliest_finish = float('inf')

        # land start, water second
        for i in range(len(waterStartTime)):
            both_finish = max(earliest_land_finish, waterStartTime[i]) + waterDuration[i]
            earliest_finish = min(earliest_finish, both_finish)
        
        # water start, land second
        for i in range(len(landStartTime)):
            both_finish = max(earliest_water_finish, landStartTime[i]) + landDuration[i]
            earliest_finish = min(earliest_finish, both_finish)
        
        return earliest_finish


