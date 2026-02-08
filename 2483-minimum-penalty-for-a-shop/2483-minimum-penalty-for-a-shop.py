class Solution:
    def bestClosingTime(self, customers: str) -> int:
        n = len(customers)
        i = 0
        best_i = 0
        while i < n:
            if customers[i] == 'Y':
                best_i = i + 1
                i += 1
            else:
                count_y = 0
                count_n = 0
                j = i
                while j < n:
                    if customers[j] == 'N':
                        count_n += 1
                        j += 1
                    else:
                        count_y += 1
                        if count_y > count_n:
                            i = j
                            best_i = i + 1
                            break
                        j += 1
                    if j == n:
                        return best_i
                i += 1
                
        return best_i
