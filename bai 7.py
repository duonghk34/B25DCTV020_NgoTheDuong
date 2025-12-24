import math
def solution(arr, N):
    uoc_chung_max = 0
    for i in arr:
        uoc_chung_1_cap = math.gcd(i[0], i[1])
        if uoc_chung_1_cap > uoc_chung_max:
            uoc_chung_1_cap = uoc_chung_max
    return uoc_chung_max
