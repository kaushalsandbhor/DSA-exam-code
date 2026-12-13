def selection_sort(salaries):
    arr = salaries.copy()
    n = len(arr)
    for i in range(n - 1):
        min_index = i
        for j in range(i + 1, n):
            if arr[j] < arr[min_index]:
                min_index = j
        arr[i], arr[min_index] = arr[min_index], arr[i]
    return arr

def bubble_sort(salaries):
    arr = salaries.copy()
    n = len(arr)
    for i in range(n - 1):
        swapped = False
        for j in range(n - 1 - i):
            if arr[j] > arr[j + 1]:
                arr[j], arr[j + 1] = arr[j + 1], arr[j]
                swapped = True
        if not swapped:
            break
    return arr

salaries = list(map(float, input("Enter employee salaries separated by spaces: ").split()))

s = selection_sort(salaries)
print("Selection Sort:", s)
b = bubble_sort(salaries)
print("Bubble Sort:", b)

top5 = s[-5:]
top5.reverse()
print("Top 5 Highest Salaries:")
for x in top5:
    print(x)
