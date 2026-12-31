def insertion_sort(a):
    n = len(a)
    for i in range(n-1):
        minIndex = i
        for j in range(i+1,n):
            if a[j] > a[minIndex]:
                minIndex = j
        a[i],a[minIndex] = a[minIndex],a[i]
    return a
array = [1,4,3,2,5,6,8,7,9]
print(insertion_sort(array))