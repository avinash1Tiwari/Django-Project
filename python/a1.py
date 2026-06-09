def binarySerach(arr,start,end,key):
    if start>end:
        return -1
    
    mid = start + (end-start)//2
    if arr[mid] == key:
        return mid
    elif arr[mid]<key:
        return binarySerach(arr,mid+1,end,key)
    else:
        return binarySerach(arr,start,mid-1,key)
    

arr = [2,7,9,11,12,13,16,17,20]
index = binarySerach(arr,0,len(arr)-1,142)

if index == -1:
  print("element not found")
else:
    print("element found at index : " , index)