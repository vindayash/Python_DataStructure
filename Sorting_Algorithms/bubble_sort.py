"""
Bubble sort:

Bubble Sort is the simplest sorting algorithm that works by repeatedly swapping the adjacent elements if they are in the wrong order.

Bubble Sort algorithm, sorts an array by repeatedly comparing adjacent elements and swapping them if they are in the wrong order.
The algorithm iterates through the array multiple times, with each pass pushing the largest unsorted element to its correct position at the end.
Code includes an optimization: if no swaps are made during a pass, the array is already sorted, and the sorting process stops.
"""

def bubble_sort(array_with_values: list) -> list:
    length_of_list = len(array_with_values)

    for i in range(length_of_list):
        swapped = False

        for j in range(0, length_of_list-i-1):
            if array_with_values[j] > array_with_values[j+1]:
                array_with_values[j], array_with_values[j+1] = array_with_values[j+1], array_with_values[j]
                swapped = True

        if not swapped:
            break

    return array_with_values


unsorted_list = [22, 43, 21, 15, 66, 88, 100, 65, 78, 22, 63]
sorted_list = bubble_sort(unsorted_list)
print(sorted_list)