

def merge_sort_with_steps(stops):
    steps = []

    def sort(items, depth=0):
        indent = "  " * depth

        #this is the base case
        if len(items) <= 1:
            steps.append(f"{indent}Base case: {items}")
            return items.copy()

        #splits the list
        middle = len(items) // 2
        left = items[:middle]
        right = items[middle:]

        steps.append(f"{indent}Splitting: {items}")
        steps.append(f"{indent}Left: {left}")
        steps.append(f"{indent}Right: {right}")

        #using recursion to sort both halves
        leftdone = sort(left, depth + 1)
        rightdone = sort(right, depth + 1)

        #combining the two sorted halves
        result = []
        i = 0
        j = 0

        while i < len(leftdone) and j < len(rightdone):
            steps.append(
                f"{indent}Comparing {leftdone[i]} and {rightdone[j]}"
            )

            if leftdone[i][1] >= rightdone[j][1]:
                result.append(leftdone[i])
                steps.append(f"{indent}Taking {leftdone[i]}")
                i += 1
            else:
                result.append(rightdone[j])
                steps.append(f"{indent}Taking {rightdone[j]}")
                j += 1

        #adding the remaining elements
        if i < len(leftdone):
            steps.append(f"{indent}Adding remaining left elements: {leftdone[i:]}")

        if j < len(rightdone):
            steps.append(f"{indent}Adding remaining right elements: {rightdone[j:]}")

        result.extend(leftdone[i:])
        result.extend(rightdone[j:])

        steps.append(f"{indent}Merged result: {result}")

        return result

    sorted_stops = sort(stops)

    return sorted_stops, steps
#test variables
if __name__ == "__main__":
    bus_stops = [
        ("library", 20),
        ("farm", 25),
        ("hotel", 29),
        ("dropper", 10),
        ("valley", 5)
    ]

    sorted_stops, steps = merge_sort_with_steps(bus_stops)

    print("Sorted Shuttle Stops:")

    for name, crowd in sorted_stops:
        print(name, "-", crowd)

    print("\nMerge Sort Steps:")

    for step in steps:
        print(step)


