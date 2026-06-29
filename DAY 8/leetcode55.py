class Solution(object):
    def canJump(self, nums):
        maxReach = 0

        for i in range(len(nums)):
            if i > maxReach:
                return False

            maxReach = max(maxReach, i + nums[i])

        return True


nums = list(map(int, input("Enter array elements: ").split()))

obj = Solution()
print(obj.canJump(nums))