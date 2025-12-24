#Bài 1
arr = list(map(int, input().split()))
N, M = int(input())
arr_new = sorted(arr)
tong = 0 
for i in range(M, N, M):
    tong += arr_new[i]
print(tong)
#Bài 4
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
#Bài 6
def solution(arr, N):
    count = []
    for i in arr:
        if i in count:
            count += 1
        else:
            count = 1
    vote_max = 0
    answer = 0
    for j in count:
        if count[j] > vote_max:
            vote_max = count[j]
            answer = j
        elif count[j] ==vote_max:
            if j > answer:
                answer = j
return answer 
#Bài 7
import math
def solution(arr, N):
    uoc_chung_max = 0
    for i in arr:
        uoc_chung_1_cap = math.gcd(i[0], i[1])
        if uoc_chung_1_cap > uoc_chung_max:
            uoc_chung_1_cap = uoc_chung_max
    return uoc_chung_max
#Bài 8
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
