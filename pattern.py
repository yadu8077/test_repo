
# for i in range(5):
#     for j in range(5):
#         print("*",end="")
#     print()

# *
# * *
# * * *
# * * * *

# for i in range(1,6):
#     for j in range(i):
#         print(i,end=" ")
#     print()
#     1
#     1 2
#     1 2 3
#     1 2 3 4
#     1 2 3 4 5
    #
    # for i in range(1,6):
    #     for j in range(1,i+1):
    #          print(j,end=" ")
    #     print()

# # 11111
# # 2222
# # 333
# # 5
# s=0
# for i in range(5,0,-1):
#     s=s+1
#     for j in range(1,i+1):
#          print(s,end=" ")
#     print()
# 55555
# 5555
# 555
# 55
# 5
# for i in range(5,0,-1):
#     for j in range(1,i+1):
#          print("5",end=" ")
#     print()
# 1
# 33
# 555
# 7777
# 99999

for i in range(5):
    odd=2*i+ 1
    for j in range(i+1):
        print(odd,end=" " )
    print()


