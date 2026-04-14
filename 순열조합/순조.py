# arr = [1,2,3,4]
# n = 3
# per_list = []
# visited1 = [0]*4
# cnt = 0
# 순열
# def Per(arr):
#     global cnt
#     if len(per_list) == n:
#         print(*per_list)
#         cnt+=1
#         return
#
#     for i in range(4):
#         if visited1[i]==1: continue
#         visited1[i]=1
#         per_list.append(arr[i])
#         Per(arr)
#         visited1[i]=0
#         per_list.pop()
# Per(arr)
# print(cnt)


# arr = [1,2,3,4]
# n = 3
# per_list = []
# cnt = 0
# # 중복순열
# def Re(k):
#     global cnt
#     if k == n:
#         print(*per_list)
#         cnt+=1
#         return
#     for i in range(4):
#         per_list.append(arr[i])
#         Re(k+1)
#         per_list.pop()
# Re(0)
# print(cnt)

# 조합
arr = ['A', 'B', 'C', 'D', 'E']
path = []

n = 3

def KFC(lev, start):
    if lev == n:
        print(*path)
        return

    for i in range(start, 5):
        path.append(arr[i])
        KFC(lev + 1, i + 1)
        path.pop()

KFC(0, 0)
