class Solution:
    def earliestFinishTime(self, landStartTime: List[int], landDuration: List[int], waterStartTime: List[int], waterDuration: List[int]) -> int:
        earliest = float('inf')
        for i in range(len(landStartTime)):
            land_end = landStartTime[i] + landDuration[i]
            for j in range(len(waterStartTime)):
                if waterStartTime[j] <= land_end:
                    earliest = min(earliest, land_end + waterDuration[j])
                else:
                    earliest = min(earliest, waterStartTime[j] + waterDuration[j])
        
        for i in range(len(waterStartTime)):
            water_end = waterStartTime[i] + waterDuration[i]
            for j in range(len(landStartTime)):
                if landStartTime[j] <= water_end:
                    earliest = min(earliest, water_end + landDuration[j])
                else:
                    earliest = min(earliest, landStartTime[j] + landDuration[j])
        
        return earliest
        