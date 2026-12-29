#@ linear
def linear(items, x):
    for i in range(len(items)):
        if items[i] == x:
            return i
    return -1
#@ end

#@ binary
def binary(items, x):
    a, b = 0, len(items) - 1
    while a <= b:
        mid = (a + b) // 2
        if items[mid] == x:
            return mid
        if items[mid] < x:
            a = mid + 1
        else:
            b = mid - 1
    return -1
#@ end
