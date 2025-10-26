# Ask the user to input numbers separated by spaces
arr = input("Enter numbers separated by spaces: ")

# Convert the input string to a list of integers
array = [int(x) for x in arr.split()]

def insertion_sort(array):
    # Sort in decreasing order
    for i in range(1, len(array)):
        key = array[i]
        j = i - 1
        # Change comparison for decreasing order
        while j >= 0 and key < array[j]:
            array[j + 1] = array[j]
            j -= 1
        array[j + 1] = key
    return array

# Call the function and print the result
sorted_array = insertion_sort(array)
print("Sorted array (decreasing order):", sorted_array)
