
import numpy as np

# 1. Create an Array
Numbers = np.array([10, 20, 30, 40, 50])
print("Array:", Numbers)

# 2. Create an Array of Zeros
Zeros = np.zeros(5)
print("Zeros:", Zeros)

# 3. Create an Array of Ones
Ones = np.ones(5)
print("Ones:", Ones)

# 4. Create an Array with a Specific Value
Full = np.full(5, 100)
print("Full:", Full)

# 5. Create a Sequence using arange()
Range = np.arange(1, 11)
print("Arange:", Range)

# 6. Create Evenly Spaced Values using linspace()
Line = np.linspace(1, 10, 5)
print("Linspace:", Line)

# 7. Check Array Data Type
print("Data Type:", Numbers.dtype)

# 8. Check Number of Dimensions
print("Dimensions:", Numbers.ndim)

# 9. Check Array Shape
print("Shape:", Numbers.shape)

# 10. Check Total Number of Elements
print("Size:", Numbers.size)

# 11. Array Indexing
print("First Element:", Numbers[0])
print("Last Element:", Numbers[-1])

# 12. Array Slicing
print("Slicing:", Numbers[1:4])

# 13. Array Reshaping
NewArray = np.array([1, 2, 3, 4, 5, 6])
Reshape = NewArray.reshape(2, 3)
print("Reshaped Array:\n", Reshape)

# 14. Mathematical Operations
print("Addition:", Numbers + 5)
print("Subtraction:", Numbers - 5)
print("Multiplication:", Numbers * 2)
print("Division:", Numbers / 2)

# 15. Maximum, Minimum, Sum and Average
print("Maximum:", np.max(Numbers))
print("Minimum:", np.min(Numbers))
print("Sum:", np.sum(Numbers))
print("Average:", np.mean(Numbers))

# 16. Sorting
Unsorted = np.array([50, 20, 40, 10, 30])
print("Sorted:", np.sort(Unsorted))

# 17. Unique Values
Duplicate = np.array([10, 20, 10, 30, 20, 40])
print("Unique:", np.unique(Duplicate))

# 18. Vectorised Operations
Scores = np.array([40, 50, 60, 70, 80])
print("Updated Scores:", Scores + 10)

# 19. Broadcasting
EmployeeScores = np.array([[10, 20, 30],
                           [40, 50, 60]])
Bonus = np.array([5, 5, 5])
print("Broadcasting:\n", EmployeeScores + Bonus)

# 20. Two-Dimensional Array
Matrix = np.array([[10, 20], [30, 40]])
print("2D Array:\n", Matrix)
print("2D Dimensions:", Matrix.ndim)
print("2D Shape:", Matrix.shape)
