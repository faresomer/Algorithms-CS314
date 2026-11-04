def merge_sort(arr):
  if len(arr) <= 1:
    return arr
  mid = len(arr) // 2
  left = merge_sort(arr[:mid])
  right = merge_sort(arr[mid:])
  return merge(left, right)


def merge(L, R):
  out, i, j = [], 0, 0
  while i < len(L) and j < len(R):
    if L[i] <= R[j]:
      out.append(L[i])
      i += 1
    else:
      out.append(R[j])
      j += 1
  return out + L[i:] + R[j:]


def partition(A, p, r):
  x = A[r]
  i = p - 1
  for j in range(p, r):
    if A[j] <= x:
      i += 1
      A[i], A[j] = A[j], A[i]
  A[i + 1], A[r] = A[r], A[i + 1]
  return i + 1


# Test Cases
print("\n--- Merge Sort & Partition Test ---")
print("Merge Sort [9, 4, 7, 1, 6, 3]:", merge_sort([9, 4, 7, 1, 6, 3]))
arr_p = [3, 8, 2, 5, 1, 4, 7, 6]
q_val = partition(arr_p, 0, len(arr_p) - 1)
print(f"Partition Result: {arr_p} | Pivot Index q = {q_val + 1}")