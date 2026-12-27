class Solution:
    def singleNonDuplicate(self, A: List[int]) -> int:

        n = len(A)
        start = 0
        end = n - 1

        if n == 1:
            return A[0]

        while start <= end:
            mid = start + (end - start) // 2

            if mid == 0 and A[0] != A[1]:
                return A[mid]

            if mid == n - 1 and A[n - 1] != A[n - 2]:
                return A[mid]

            if A[mid - 1] != A[mid] and A[mid] != A[mid + 1]:
                return A[mid]

            if mid % 2 == 0:    
                if A[mid - 1] == A[mid]:
                    end = mid - 1
                else:
                    start = mid + 1
            else:
                if A[mid - 1] == A[mid]:
                    start = mid + 1
                else:
                    end = mid - 1