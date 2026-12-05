def candyDistribution(numAdults, numChildren):
    children = numChildren + 1
    full_bags = numAdults // 4
    served = full_bags * 8

    if children <= served:
        bags_needed = (children + 7) // 8
        return (bags_needed - 1) * 5

    remaining = children - served
    extra = 12 - (numAdults % 4)

    if remaining <= extra:
        return full_bags * 5

    remaining -= extra
    additional_bags = (remaining + 11) // 12

    return (full_bags + additional_bags) * 5

print(candyDistribution(numAdults = 9, numChildren = 15))