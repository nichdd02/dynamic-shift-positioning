def selectionSort(sortlist: list):
    list_size = len(sortlist)
    sorted = False
    for i in range(list_size):
        swaps = False
        smallest_idx = i
        for j in range(i+1, list_size):
            if sortlist[j][0] < sortlist[smallest_idx][0]:
                smallest_idx = j
        if smallest_idx != i:
            temp = sortlist[i]
            sortlist[i] = sortlist[smallest_idx]
            sortlist[smallest_idx] = temp
            swaps = True
    if not swaps:
        return True

# Unit test
if __name__ == "__main__":
    import random
    test_size = 10
    num_list = [random.randint(0, 100) for num in range(test_size)]
    print(f"Unsorted list: {num_list}")
    selectionSort(num_list)
    print(f"Sorted list: {num_list}")                