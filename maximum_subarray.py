# Function to find the maximum contiguous subarray sum
# This version explicitly uses a 'start' and 'end' pointer
# to visualize the sliding window.

def max_subarray(arr):
    """
    Finds the maximum contiguous subarray sum using an explicit
    sliding window with start and end pointers.

    Args:
        arr (list): A list of integers.

    Returns:
        int: The maximum sum of any contiguous subarray.
    """
    if not arr:
        return 0

    start = 0
    max_sum = arr[0]
    current_sum = 0
    
    # We use a single loop with 'end' as the loop index.
    for end in range(len(arr)):
        # Step 3: Grow the window by adding the current element.
        current_sum += arr[end]

        # Step 4: Check for a new maximum.
        if current_sum > max_sum:
            max_sum = current_sum

        # Step 5: Shrink/Slide the window if the sum is negative.
        # This is where the 'start' pointer moves.
        if current_sum < 0:
            current_sum = 0
            start = end + 1 # Start a new window from the next element
            
    return max_sum


