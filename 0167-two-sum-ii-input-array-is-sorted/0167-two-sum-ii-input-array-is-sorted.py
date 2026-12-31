class Solution:
    def twoSum(self, numbers: list[int], target: int) -> list[int]:
        l, r = 0 , len(numbers)-1
        currSum = float('inf')
        while(l<len(numbers)):
            currSum = numbers[l] + numbers[r]
            if currSum == target:
                return [l+1,r+1]
            elif currSum > target:
                r-=1
            else:
                l+=1
        return [l+1, r+1]