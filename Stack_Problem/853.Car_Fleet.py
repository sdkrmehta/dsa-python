def carFleet(target, position, speed):
    cars = sorted(zip(position, speed), reverse=True)

    stack = []

    for pos, spd in cars:
        time = (target - pos) / spd

        if not stack or time > stack[-1]:
            stack.append(time)

    return len(stack), cars, stack

print(carFleet(target = 12, position = [10, 8, 0, 5, 3], speed = [2, 4, 1, 1, 3]))
print(carFleet(target = 100, position = [0, 2, 4], speed = [4, 2, 1]))
print(carFleet(target = 10, position = [3], speed = [3]))