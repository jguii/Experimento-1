def mergeSort(A, i, f):
    if i >= f:
        return
    m = (i + f) // 2
    mergeSort(A, i, m)
    mergeSort(A, m+1, f)
    merge(A, i, m, f)

def merge(A, i, m, f):
    left = A[i : m+1]
    right = A[m+1 : f+1]
    il, ir = 0, 0
    k = i
    tam_l, tam_r = len(left), len(right)
    while il <= tam_l-1 and ir <= tam_r-1:
        if left[il] <= right[ir]:
            A[k] = left[il]
            k += 1
            il += 1
        else:
            A[k] = right[ir]
            k+= 1
            ir += 1
    while il < len(left):
        A[k] = left[il]
        il += 1
        k += 1
    while ir < len(right):
        A[k] = right[ir]
        ir += 1
        k += 1
    return A