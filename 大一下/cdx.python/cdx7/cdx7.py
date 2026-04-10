"""
#快速排序
def quick_sort(shuzu):
    if len(shuzu) <= 1:
        return shuzu
    pivot = shuzu[len(shuzu) // 2]
    left = [x for x in shuzu if x < pivot]
    middle = [x for x in shuzu if x == pivot]
    right = [x for x in shuzu if x > pivot]
    return quick_sort(left) + middle + quick_sort(right)

shuzu = [3, 6, 8, 10, 1, 2, 1]
print("快速排序后的数组：", quick_sort(shuzu))
"""

#归并排序
def merge_sort(shuzu):
    if len(shuzu) <= 1:
        return shuzu
    mid = len(shuzu) // 2
    left_half = shuzu[:mid]
    right_half = shuzu[mid:]
    return merge(merge_sort(left_half), merge_sort(right_half))

def merge(left, right):
    merged = []
    left_index = 0
    right_index = 0

    while left_index < len(left) and right_index < len(right):
        if left[left_index] <= right[right_index]:
            merged.append(left[left_index])
            left_index += 1
        else:
            merged.append(right[right_index])
            right_index += 1

    merged.extend(left[left_index:])
    merged.extend(right[right_index:])
    return merged

shuzu = [5, 61, 8, 4 , 46, 23, 106, 1, 2, 51]
print("归并排序后的数组：", merge_sort(shuzu))