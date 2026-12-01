from collections import defaultdict


def getItems(inputPath="./input.txt"):
    return [int(line.strip()) for line in open(inputPath)]


def getSolution(items):
    itemCounts = defaultdict(int)
    while len(items) != 0:
        item = items.pop()
        itemCounts[item] += 1

    answer = 1

    for item, count in sorted(
        itemCounts.items(), key=lambda item: item[1], reverse=True
    )[:3]:
        answer *= item

    return answer


if __name__ == "__main__":
    items = getItems()
    solution = getSolution(items)
    print("Part 1: ", solution)
