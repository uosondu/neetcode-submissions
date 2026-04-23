class Solution:
    def replaceElements(self, arr: List[int]) -> List[int]:
        """
        [2, 4, 5, 3, 1, -1]
        prev = 2, 
        1.prev = 1
        [2, 4, 5, 3, 1, -1]

        2. prev = 1
        []

        """
        prev = arr[-1]
        arr[-1] = -1
        for i in range(len(arr)- 2, -1, -1):
            print(prev, arr[i + 1])
            if prev > arr[i + 1]:
                prev, arr[i] = arr[i], prev
            
            else:
                prev, arr[i] = arr[i], arr[i + 1]

        return arr


