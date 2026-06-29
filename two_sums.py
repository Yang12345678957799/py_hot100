"""
给定一个整数数组 nums 和一个整数目标值 target，请你在该数组中找出 和为目标值 target  的那 两个 整数，并返回它们的数组下标。

你可以假设每种输入只会对应一个答案，并且你不能使用两次相同的元素。

你可以按任意顺序返回答案。

示例 1：
输入：nums = [2,7,11,15], target = 9
输出：[0,1]
解释：因为 nums[0] + nums[1] == 9 ，返回 [0, 1] 。
"""
from typing import List

class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        idx = {}  # 创建一个空哈希表（字典）
        for j, x in enumerate(nums):  # x=nums[j]
            if target - x in idx:  # 在左边找 nums[i]，满足 nums[i]+x=target
                return [idx[target - x], j]  # 返回两个数的下标
            idx[x] = j  # 保存 nums[j] 和 j


# ========== 下面是测试执行的部分 ==========
if __name__ == "__main__":
    # 1. 创建类的实例（相当于用模板造一个具体的对象）
    solution = Solution()

    # 2. 调用对象的 twoSum 方法，传入测试数据，接收返回结果
    result = solution.twoSum(nums=[2, 8, 7, 15], target=9)

    # 3. 打印结果，验证是否正确
    print("计算结果：", result)