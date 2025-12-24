def solution(arr, N, M):
    tong_3_so = sum(arr[0:M])
    tong_be = tong_3_so
    tong_lon = tong_3_so
    for i in range(M, N):
        arr = arr[i] - arr[i - M] + tong_3_so
        if tong_3_so > tong_lon:
            tong_3_so = tong_lon
        if tong_3_so < tong_be:
            tong_3_so = tong_be
    print(tong_lon - tong_be)
if "_name_" == "_main_":
    arr = list(map(int, input.split()))
    N, M = int(input())
    solution(arr, N, M)
