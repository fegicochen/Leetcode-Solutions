import random
class RandomizedSet:

    def __init__(self):
        self.val_to_idx = {}
        self.list = []
        
    def insert(self, val: int) -> bool:
        if val not in self.val_to_idx:
            self.list.append(val)
            idx = len(self.list) - 1
            self.val_to_idx[val] = idx
            return True
        
        return False
        

    def remove(self, val: int) -> bool:
        if val not in self.val_to_idx:
            return False
        
        idx = self.val_to_idx[val] # idx of val we deleting
        last_val = self.list[-1] # last val of list

        self.list[idx] = last_val # update idx to last val so switch
        self.val_to_idx[last_val] = idx

        self.list.pop() # pop last val
        del self.val_to_idx[val] # del val to idx

        return True
        
    def getRandom(self) -> int:
        random_val = random.choice(self.list)

        return random_val

"""
[2]
getRandom
    random = Math.random() = 0 to 1
    len(arr) - 1 = 10 * random

remove:
swap val and last element and pop
update the dict of the rand el we switched
dict = {val:idx}
list = []
append to list and add val and idx to dict
"""
        


# Your RandomizedSet object will be instantiated and called as such:
# obj = RandomizedSet()
# param_1 = obj.insert(val)
# param_2 = obj.remove(val)
# param_3 = obj.getRandom()