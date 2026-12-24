# #Brute Force Method
# # In this Brute force method we basically, arrange the elements the last one to first and the first one to last and the mid element remains in middle, so that we get our output as reversed
# def brute_force(arr): 
#     i=0
#     n=len(arr)
#     arr[i],arr[n-1-i] = arr[n-1-i],arr[i] #Basically the arr[i]=0 th index, at the same time the arr[n-1-i] means that the -1 is the negative index comes from last, they both exchange the elements
#     return arr
# arr=[1,2,3,4,5]
# print("Reversed Array", brute_force(arr))


#Optimal Approach

def optimal(arr):
    return arr[::-1] #Built-in method basically the arr[::-1] means arr[start:stop:step], python automatically specify its values and step is -1
arr=[1,2,3,4,5]
print("Reversed Array", optimal(arr))

