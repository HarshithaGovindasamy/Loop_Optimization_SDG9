# optimized.py

def sum_unrolled(arr):
    """Simulate loop unrolling"""
    total = 0
    for i in range(0, len(arr), 4):
        total += arr[i]
        if i+1 < len(arr): total += arr[i+1]
        if i+2 < len(arr): total += arr[i+2]
        if i+3 < len(arr): total += arr[i+3]
    return total

def sum_fused(arr):
    """Simulate loop fusion/fission: sum and sum of squares"""
    total = 0
    total_sq = 0
    for x in arr:
        total += x
        total_sq += x*x
    return total, total_sq

def sum_code_motion(arr, factor):
    """Simulate code motion: factor moved outside loop"""
    return sum(x * factor for x in arr)
