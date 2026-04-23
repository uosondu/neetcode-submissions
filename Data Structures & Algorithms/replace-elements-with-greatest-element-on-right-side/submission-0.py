class Solution:
    def replaceElements(self, arr: List[int]) -> List[int]:
        """
        [2, 4, 5, 3, 1, 2]
        [5, 5, 3, 2, 2, -1]

        [3, 3]
        [3, -1]

        """
        new_arr = [-1] * len(arr)
        for i in range(len(arr)- 2, -1, -1):
            if new_arr[i + 1] > arr[i + 1]:
                new_arr[i] = new_arr[i + 1]
            
            else:
                new_arr[i] = arr[i + 1]

        return new_arr


