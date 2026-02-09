class Solution:
    def bestClosingTime(self, customers: str) -> int:
        best_index = 0
        max_points = 0
        curr_points = 0
        for i, v in enumerate(customers):
            if v == 'Y':
                curr_points += 1
                if curr_points > max_points:
                    best_index = i + 1
                    max_points = curr_points
            else:
                curr_points -= 1
        
        return best_index


        