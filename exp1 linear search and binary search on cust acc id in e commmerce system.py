def linear_search(ids, target):
    for i in range(len(ids)):
        if ids[i] == target:
            return i
    return -1

def binary_search(ids, target):
    left = 0
    right = len(ids) - 1
    while left <= right:
        mid = (left + right) // 2
        if ids[mid] == target:
            return mid
        elif target < ids[mid]:
            right = mid - 1
        else:
            left = mid + 1
    return -1

ids = list(map(int, input("Enter customer IDs separated by spaces: ").split()))
target = int(input("Enter customer ID to search: "))

pos = linear_search(ids, target)
if pos != -1:
    print("Linear Search: Found at index", pos)
else:
    print("Linear Search: Not Found")

sorted_ids = sorted(ids)
print("Sorted IDs:", sorted_ids)
pos = binary_search(sorted_ids, target)
if pos != -1:
    print("Binary Search: Found at index", pos)
else:
    print("Binary Search: Not Found")
