# numbers = [10, 10, 8, 5]
# numbers = [-10, -5, -20, -2]
numbers = [5, 5, 5]
# numbers = []

if not numbers:
    print("List is empty")

else:
    largest = numbers[0]
    smallest = numbers[0]
    second = None

    # Find largest
    for i in numbers:
        if i > largest:
            largest = i

    # Find smallest
    for i in numbers:
        if i < smallest:
            smallest = i

    # Find second-largest distinct number
    for j in numbers:
        if j < largest and (second is None or j > second):
            second = j

    print(f"Largest number: {largest}")
    print(f"Smallest number: {smallest}")

    if second is None:
        print("Second largest: Does not exist")
    else:
        print(f"Second largest: {second}")
        print(f"Sum of top two: {largest + second}")









        