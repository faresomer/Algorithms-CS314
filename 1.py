def insertion_sort_counter(arr):
  A = list(arr)
  comparisons = 0
  shifts = 0
  for j in range(1, len(A)):
    key = A[j]
    i = j - 1
    while i >= 0:
      comparisons += 1
      if A[i] > key:
        A[i + 1] = A[i]
        shifts += 1
        i -= 1
      else:
        break
    A[i + 1] = key
  return A, comparisons, shifts


# Test Cases
print("--- Insertion Sort Test ---")
print("Array [4, 3, 2, 1]:", insertion_sort_counter([4, 3, 2, 1]))
print("Array [1, 2, 3, 4]:", insertion_sort_counter([1, 2, 3, 4]))