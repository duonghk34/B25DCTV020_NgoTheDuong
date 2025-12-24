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