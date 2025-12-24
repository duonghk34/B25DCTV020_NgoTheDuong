def solution(arr, N, J):
    tong = sum(arr)
    so_keo_sau_chia = J % tong 
    if so_keo_sau_chia == 0:
        so_keo_sau_chia = tong
    for i in range(n):
        so_keo_sau_chia -= arr[i] 
        if so_keo_sau_chia <= 0:
            return i + 1
if _name_ == "_main_":
    N, J = int(input())
    arr = list(map(int, input().split()))
    print(solution(arr, N, J))

