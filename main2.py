def binary_search(arr, target):
    low = 0
    high = len(arr) - 1
    while low <= high:
        mid = (low + high) // 2
        if arr[mid] == target:
            return mid
        elif arr[mid] < target:
            low = mid + 1
        else:
            high = mid - 1
    return - 1

O(logn)- в худшем и среднем случае
O(1)-в лучшем случае

import random
my_list = sorted([random.randint(1, 1000) for _ in range(100)])
element1 = my_list[random.randint(0, 99)]
index1 = binary_search(my_list, element1)
print(f"{element1}: {index1}")
element2 = 1001
index2 = binary_search(my_list, element2)
print(f"{element2}: {index2}")


import time
import matplotlib.pyplot as plt
def linear_search(data_list, item):
    for i in range(len(data_list)):
        if data_list[i] == item:
            return i
        return -1
list_sizes = [100, 1000, 10000, 100000]
binary_times = []
linear_times = []
for size in list_sizes:
    data = sorted([random.randint(1, size * 10) for _ in range(size)])
    search_item = random.randint(1, size * 10)
    start_time = time.time()
    binary_search(data, search_item)
    end_time = time.time()
    binary_times.append(end_time - start_time)
    start_time = time.time()
    linear_search(data, search_item)
    end_time = time.time()
    linear_times.append(end_time - start_time)
    