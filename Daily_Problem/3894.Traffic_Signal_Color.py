def trafficSignal(timer):
    if timer == 0:
        return "Green"
        
    if timer == 30:
        return "Orange"

    if 30 < timer <= 90:
        return "Red"

    return "Invalid"

print(trafficSignal(timer = 60))
print(trafficSignal(timer = 5))