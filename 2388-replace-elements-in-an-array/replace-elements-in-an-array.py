class Solution(object):
    def arrayChange(self, nums, operations):
        mp = {}

        for i in range(len(nums)):
            mp[nums[i]] = i

        for op in operations:
            prev = op[0]
            upd = op[1]

            idx = mp[prev]
            nums[idx] = upd
            del mp[prev]
            mp[upd] = idx

        return nums