class Solution(object):
    def isPowerOfThree(self, n):
        if n <= 0:
            return False

        while n % 3 == 0:
            n = n // 3

        return n == 1
# Take input from the user
n = int(input("Enter a number: "))

# Create an object of the class
obj = Solution()

# Call the function and print the result
print(obj.isPowerOfThree(n))