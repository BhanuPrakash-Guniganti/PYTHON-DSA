# # Brute Force Method
# def brute_force(arr):
#     n=len(arr)
#     for i in range (n-1):
#         if (arr[i] > arr[i+1]):
#             return False
#     return True
# arr=[2,3,4,5,2,36,5,7]
# print("Sorted? : " , brute_force(arr))



# Optimal Approach

def optimal(arr):
    return all(arr[i] <= arr[i+1] for i in range (len(arr)-1))
arr=[2,3,4,5,2,36,5,7]
print("Sorted? : ", optimal(arr))