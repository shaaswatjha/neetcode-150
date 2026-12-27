# https://leetcode.com/problems/product-of-array-except-self/


class Solution:
    def productExceptSelf(self, nums: list[int]) -> list[int]:
        n = len(nums)
        output = [1] * n

        prefix = 1
        for i in range(n - 1):
            prefix *= nums[i]
            output[i + 1] = prefix

        postfix = 1
        for i in range(n - 1, 0, -1):
            postfix *= nums[i]
            output[i - 1] *= postfix

        return output
