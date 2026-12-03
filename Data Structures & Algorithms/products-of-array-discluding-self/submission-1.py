class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        output = []

        total = 1
        countZero = 0
        for num in nums:
            if num != 0:
                total = total * num
            else:
                countZero = countZero + 1

        for num in nums:
            if countZero > 1:
                output.append(0)
            elif countZero == 1:
                if num == 0:
                    output.append(total)
                else:
                    output.append(0)
            else:
                output.append(total // num)
        
        return output