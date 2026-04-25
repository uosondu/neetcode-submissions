class Solution:
    def minOperations(self, logs: List[str]) -> int:
        """
        [d1, d21]
        []
        [d1, d5]

        """
        stack = []
        for log in logs:
            if log == "../":
                if stack:
                    stack.pop()
                continue     
            elif log == "./":
                continue 
            else:
                stack.append(log)

        return len(stack)

            