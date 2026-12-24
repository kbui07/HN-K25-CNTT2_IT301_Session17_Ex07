
def merge_sort_by(a, key):
    # Merge sort ổn định theo hàm key; trả list mới, không sửa a.
    if len(a) <= 1:
        return a[:]

    mid = len(a) // 2

    left = merge_sort_by(a[:mid], key)
    right = merge_sort_by(a[mid:], key)

    result = []
    i = 0
    j = 0

    # Khi hai khóa bằng nhau, lấy phần tử bên trái trước.
    while i < len(left) and j < len(right):
        if key(left[i]) <= key(right[j]):
            result.append(left[i])
            i += 1
        else:
            result.append(right[j])
            j += 1

    result.extend(left[i:])
    result.extend(right[j:])

    return result


def cheapest(trips, k):
    if k <= 0:
        return []
    ranked = merge_sort_by(trips, lambda t: t[1])

    return [t[2] for t in ranked[:k]]
