def selection_sort(arr):
    for i in range(len(arr)-1):
        k = i
        for j in range(i+1,len(arr)):
            if arr[j] < arr[k]:
                k = j
        if k != i:
            tg = arr[k]
            arr[k] = arr[i]
            arr[i] = tg
def bubble_sortv1(arr):
    for i in range(len(arr)-1):
        for j in range(len(arr)-1,i+1,-1):
            if arr[j] < arr[j-1]:
                tg = arr[j]
                arr[j] = arr[j-1]
                arr[j-1] = tg
def bubble_sortv2(a):
    for i in range(len(a)-1):
        for j in range(len(a)-1-i):
            if a[j] > a[j+1]:
                tg = a[j]
                a[j] = a[j-1]
                a[j-1] = tg
def insertion_sort(a):
    for i in range(len(a)):
        key = a[i]
        j = i -1
        while j>=0 and key < a[j]:
            a[j+1] = a[j]
            j -= 1
        a[j+1] = key
list = [3,6,4,8,5,1,2]
selection_sort(list)
bubble_sortv1(list)
print('Mang sap xep tang dan bang thuat toan chon truc tiep:')
for item in list:
    print(item,'',end='')

print('\nMang sap xep tang dan bang thuat toan noi bot:')
for item in list:
    print(item,'',end='')