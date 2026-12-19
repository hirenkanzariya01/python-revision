# arr1 = [10, 20, 30]
# arr2 = [[10, 20, 30], [40, 50, 60], [70, 80, 90]]

# new_arr = []

# for i in arr2:
#     for k in i:
#         print("K -> ", k)
#         new_arr.append(k)

# print(new_arr)


# arr2 = [[10, 20, 30], [40, 50, 60], [70, 80, 90]]
# for i in arr2[0:2]:
#     for k in range(2):
#         print(i[k])

# array = [10, 12, 8, 9, 15, 13, 16, 14]
# print("Before Sort ", array)
# array.sort()
# print("After Sort ", array)
# array.sort(reverse=True)
# print("Reverse Array ", array)


# arr = [10, 30, 40, 20, 90, 70, 80, 60, 50]
# s_a = sorted(arr, reverse=True)
# print(s_a)

arr = [[10, 20, 30], [40, 50, 60]]
flatten_array = []
count = 0

for i in arr:
    for k in i:
        flatten_array.append(k)

for i in flatten_array:
    print(i, end=" ")
    count = count + 1
    if count % 2 == 0:
        print()
