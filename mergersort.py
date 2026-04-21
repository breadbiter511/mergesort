def merge(arr,low,mid,high):
    sortednumber = []
    start1 = low
    start2 = mid+1
    while(start1 <= mid)and (start2 <= high):
        if arr[start1]>arr[start2]:
            sortednumber.append(arr[start1])
            start1+= 1
        else:
            sortednumber.append(arr[start2])
            start2+= 1
    while start1<=mid:
        sortednumber.append(arr[start1])
        start1+= 1
    while start2 <= high:
        sortednumber.append(arr[start2])
        start2+= 1
    pointer = 0
    for i in range(low,high+1):
        arr[i]=sortednumber[pointer]
        pointer += 1

def mergesort(arr,low,high):
    if low<high :
        mid = (low+high)//2
        mergesort(arr,low,mid)
        mergesort(arr,mid+1,high)
        merge(arr,low,mid,high)

arr = [31,7,1,3,56,8,67,12,65]
length = len(arr)
mergesort(arr,0,length-1)
print(arr)

        