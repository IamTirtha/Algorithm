def partition(arr,low,high):
    if high<low:
        return -1
    i=low-1
    pivot=arr[high]
    # j=arr[low]
    for j in range(low,high):
        if arr[j]<=pivot:
            i+=1
            arr[i],arr[j]=arr[j],arr[i]  #pivot er left side ar right side thik korar jonno
    
    arr[i+1], arr[high] = arr[high], arr[i+1] #Pivot ke sothik jaygay boshanor jonno code

    return i+1

def quick_sort(arr,low,high):
    if low<high:
        pi=partition(arr,low,high)
        quick_sort(arr,low,pi-1)
        quick_sort(arr,pi+1,high)

arr=[40,50,90,110,400,70,10,60]  
quick_sort(arr,0,len(arr)-1)
print(arr)  




