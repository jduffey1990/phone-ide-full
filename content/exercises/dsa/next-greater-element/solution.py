def next_greater_element(nums1: list[int], nums2: list[int]) -> list[int]:
    mapper = {}
    sta = []
    final = []

    for num in nums2:
        if len(sta) == 0:
            sta.append(num)
        elif sta[-1] < num:
            while len(sta) and sta[-1] < num:
                popped = sta.pop()
                mapper[popped] = num
            sta.append(num)
        else:
            sta.append(num)

    for num in nums1:
        if num in mapper:
            final.append(mapper[num])
        else:
            final.append(-1)

    return final
