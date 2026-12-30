from collections import deque

def canFinish(numCourses, prerequisites):
    adj = [[] for _ in range(numCourses)]
    indegree = [0] * numCourses

    for u, v in prerequisites:
        adj[v].append(u)
        indegree[u] += 1

    q = deque()

    for i in range(numCourses):
        if indegree[i] == 0:
            q.append(i)

    count = 0

    while q:
        node = q.popleft()
        count += 1

        for neighbor in adj[node]:
            indegree[neighbor] -= 1

            if indegree[neighbor] == 0:
                q.append(neighbor)

    return count == numCourses

print(canFinish(numCourses = 2, prerequisites = [[1, 0]]))
print(canFinish(numCourses = 2, prerequisites = [[1, 0], [0, 1]]))