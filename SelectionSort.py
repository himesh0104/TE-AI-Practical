# Selection Sort
def selection_sort(arr):
    n = len(arr)
    for i in range (n):
        minIndx = i
        for j in range(i+1,n):
            if arr[minIndx]>= arr[j]:
                minIndx = j
        arr[i],arr[minIndx] = arr[minIndx],arr[i]
    return arr
arr = [5,6,2,4,1]
print(selection_sort(arr))
                
