def merge(internvals):
    mergedList = []
    internvals.sort(key=lambda x: x[0])     #It sorts the intervals list in-place in ascending order based on the first element (start value) of each interval.

    for interval in internvals:
        if not mergedList or mergedList[-1][1] < interval[0]:
            mergedList.append(interval)
        else:
            mergedList[-1][1] = max(mergedList[-1][1], interval[1])

    return mergedList


intervalList = [[1,3],[2,6],[8,10],[15,18]]
mergedIntervals = merge(intervalList)
print("Merged intervals:", mergedIntervals)

intervalList = [[1,4],[4,5]]
mergedIntervals = merge(intervalList)
print("Merged intervals:", mergedIntervals)

intervalList = [[4,7],[1,4]]
mergedIntervals = merge(intervalList)
print("Merged intervals:", mergedIntervals)

intervalList = [[1,4],[2,3]]
mergedIntervals = merge(intervalList)
print("Merged intervals:", mergedIntervals)