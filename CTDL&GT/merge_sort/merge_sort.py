def merge(left,right):
    result = []
    i =0
    j=0
    while i<len(left) and j < len(right):
        if left[i] <= right[j]:
            result.append(left[i])
            i+=1
        else:
            result.append(right[j])
            j+=1
    result.extend(left[i:])
    result.extend(right[j:])
    return result

def merge_sort(a):
    if len(a)<=1:
        return a[:]
    mid = len(a)//2
    left = merge_sort(a[:mid])
    right = merge_sort(a[mid:])
    return merge(left,right)

a = [3,2,4,1,5,6,7,9,0,45,34,32]

print(merge_sort(a))