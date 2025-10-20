# Python program implementing binary search algorithm
# Works on a sorted list to find the index of a target value

def binary_search_iterative(arr, target):
    """
    Iterative binary search.
    Returns the index of target if found, else -1.
    """
    left, right = 0, len(arr) - 1
    while left <= right:
        mid = (left + right) // 2
        if arr[mid] == target:
            return mid
        elif arr[mid] < target:
            left = mid + 1
        else:
            right = mid - 1
    return -1

def binary_search_recursive(arr, target, left=0, right=None):
    """
    Recursive binary search.
    Returns the index of target if found, else -1.
    """
    if right is None:
        right = len(arr) - 1
    if left > right:
        return -1
    mid = (left + right) // 2
    if arr[mid] == target:
        return mid
    elif arr[mid] < target:
        return binary_search_recursive(arr, target, mid + 1, right)
    else:
        return binary_search_recursive(arr, target, left, mid - 1)

# Main function for testing
if __name__ == "__main__":
    # Example sorted list
    sorted_list = [1, 3, 5, 7, 9, 11, 13, 15, 17, 19]
    target = int(input("Enter a number to search in the list [1,3,5,7,9,11,13,15,17,19]: "))
    
    # Test iterative
    index_iter = binary_search_iterative(sorted_list, target)
    if index_iter != -1:
        print(f"Iterative: Found {target} at index {index_iter}")
    else:
        print(f"Iterative: {target} not found")
    
    # Test recursive
    index_rec = binary_search_recursive(sorted_list, target)
    if index_rec != -1:
        print(f"Recursive: Found {target} at index {index_rec}")
    else:
        print(f"Recursive: {target} not found")
