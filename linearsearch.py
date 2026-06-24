arr = [62, 55, 6, 30, 80, 24, 50]  
target = 50

found = False

for i in range(len(arr)):
    if arr[i] == target:
        print("Element found at index:", i)
        found = True
        break

if not found:
    print("Element not found")