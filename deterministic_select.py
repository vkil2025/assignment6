
import random

def insertion_sort(arr):
    a = arr[:]
    for i in range(1, len(a)):
        key = a[i]
        j = i - 1
        while j >= 0 and a[j] > key:
            a[j+1] = a[j]
            j -= 1
        a[j+1] = key
    return a

def partition(arr, pivot):
    lows = [x for x in arr if x < pivot]
    highs = [x for x in arr if x > pivot]
    pivots = [x for x in arr if x == pivot]
    return lows, pivots, highs

def deterministic_select(arr, k):
    if len(arr) <= 5:
        return insertion_sort(arr)[k-1]

    groups = [arr[i:i+5] for i in range(0, len(arr), 5)]
    medians = [insertion_sort(g)[len(g)//2] for g in groups]

    pivot = deterministic_select(medians, (len(medians)+1)//2)

    lows, pivots, highs = partition(arr, pivot)

    if k <= len(lows):
        return deterministic_select(lows, k)
    elif k <= len(lows) + len(pivots):
        return pivot
    else:
        return deterministic_select(highs, k - len(lows) - len(pivots))
