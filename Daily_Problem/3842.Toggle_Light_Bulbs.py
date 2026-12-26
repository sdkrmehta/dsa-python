def toggleLightBulbs(bulbs):
    visited = set()

    for num in bulbs:
        if num not in visited:
            visited.add(num)
        else:
            visited.remove(num)
    if len(visited) == 0:
        return []
        
    return sorted(list(visited))

print(toggleLightBulbs(bulbs = [98,54,6,34,66,63,52,39,62,46,75,28,65,18,37]))
print(toggleLightBulbs(bulbs = [10, 30, 20, 10]))
print(toggleLightBulbs(bulbs = [100, 100]))