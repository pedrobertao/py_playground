import math

def miniMaxSum(arr):
    sn = sorted(arr)
    maxsum = -math.inf
    minsum = math.inf
    for num in enumerate(sn):
        sumnow = sum(arr) - num 
        minsum = min(sumnow, minsum)
        maxsum = max(sumnow, maxsum)
               
    print(minsum,maxsum)

def diagonalDifference(arr):
    size = len(arr)-1
    d1 = 0 
    d2 = 0
    for index, _ in enumerate(range(0, size+1)):
        d1 += arr[index][size-index] 
        d2 += arr[index][index] 
        
    return abs(d1 - d2)


def mergeSort(arr, left, mid, right):
    # Create temp arrays
    n1 = mid - left + 1
    n2 = right - mid

    L = arr[left:left + n1]
    R = arr[mid + 1:mid + 1 + n2]

    i = j = 0
    k = left

    # Merge the temp arrays back into arr[left..right]
    while i < n1 and j < n2:
        if L[i] <= R[j]:
            arr[k] = L[i]
            i += 1
        else:
            arr[k] = R[j]
            j += 1
        k += 1

    # Copy any remaining elements of L[]
    while i < n1:
        arr[k] = L[i]
        i += 1
        k += 1

    # Copy any remaining elements of R[]
    while j < n2:
        arr[k] = R[j]
        j += 1
        k += 1

def merge_sort_iterative(arr):
    n = len(arr)
    curr_size = 1

    # Merge subarrays in bottom-up manner
    while curr_size < n:
        left_start = 0
        while left_start < n - 1:
            # Find mid and right end of subarray to merge
            mid = min(left_start + curr_size - 1, n - 1)
            right_end = min(left_start + 2 * curr_size - 1, n - 1)

            merge(arr, left_start, mid, right_end)

            left_start += 2 * curr_size
        curr_size *= 2


def caesarCipher(s, k):
    alphabet = "abcdefghijklmnopqrstuvwxyz"
    rotation = k
    
    if k > len(alphabet):
        rotation = k % len(alphabet)
        
    rotated = alphabet[rotation:] + alphabet[:rotation]
    # print(alphabet)
    # print(rotated)
    word = ""
    for letter in s:
        if letter.lower() in rotated: 
            # print(letter,rotated[alphabet.find(letter)])
            foundLetter = rotated[alphabet.find(letter.lower())]
            if letter.islower():
                word += foundLetter.lower()
            else:
                word += foundLetter.upper()
        else:
            word += letter
    return word

def hightestDivisor(num):
    if num == 1:
        return num
        
    max_div = 1
    for digit in range(1,num):
        if num % digit == 0:
            max_div = max(digit, max_div)
    return max_div