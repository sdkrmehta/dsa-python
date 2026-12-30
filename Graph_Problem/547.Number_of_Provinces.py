def findCircleNum(isConnected):
        n = len(isConnected)
        visited = [False] * n
        count = 0

        def dfs(city):
            visited[city] = True

            for i in range(n):
                if isConnected[city][i] == 1 and visited[i] == False:
                    dfs(i)

        for i in range(n):
            if visited[i] == False:
                dfs(i)
                count += 1

        return count 

print(findCircleNum(isConnected = [[1, 1, 0], [1, 1, 0], [0, 0, 1]]))
print(findCircleNum(isConnected = [[1, 0, 0], [0, 1, 0], [0, 0, 1]]))