def findCenter(edges):
    degree = {}

    for edge in edges:
        degree[edge[0]] = degree.get(edge[0], 0) + 1
        degree[edge[1]] = degree.get(edge[1], 0) + 1

    for node, count in degree.items():
        if count == len(edges):
            return node

    return -1

print(findCenter(edges = [[1, 2], [2, 3], [4, 2]]))
print(findCenter(edges = [[1, 2], [5, 1], [1, 3], [1, 4]]))