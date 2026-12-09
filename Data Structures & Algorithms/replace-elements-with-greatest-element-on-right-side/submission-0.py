class Solution:
    def replaceElements(self, arr: List[int]) -> List[int]:

        lastIndex = len(arr) - 1
        greatest = arr[lastIndex]
        arr[lastIndex] = -1
        for i in range(len(arr) - 2, -1, -1):
            if arr[i] > greatest:
                temp = arr[i]
                arr[i] = greatest
                greatest = temp
            else:
                arr[i] = greatest
        return arr
