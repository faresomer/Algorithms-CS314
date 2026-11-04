def heapify(a, n, i):
  largest = i
  l, r = 2 * i + 1, 2 * i + 2
  if l < n and a[l] > a[largest]:
    largest = l
  if r < n and a[r] > a[largest]:
    largest = r
  if largest != i:
    a[i], a[largest] = a[largest], a[i]
    heapify(a, n, largest)


def build_max_heap(a):
  n = len(a)
  for i in range(n // 2 - 1, -1, -1):
    heapify(a, n, i)
  return a


def heap_sort(a):
  n = len(a)
  build_max_heap(a)
  for end in range(n - 1, 0, -1):
    a[0], a[end] = a[end], a[0]
    heapify(a, end, 0)
  return a


def max_heap_insert(heap, key):
  heap.append(key)
  i = len(heap) - 1
  while i > 0:
    parent = (i - 1) // 2
    if heap[i] > heap[parent]:
      heap[i], heap[parent] = heap[parent], heap[i]
      i = parent
    else:
      break
  return heap


# Test Cases
print("\n--- Heap Sort & Operations Test ---")
print("Build Max Heap [3, 9, 2, 1, 4, 5]:", build_max_heap([3, 9, 2, 1, 4, 5]))
print("Insert 15 into Max Heap:", max_heap_insert([16, 14, 10, 8, 7, 9, 3], 15))