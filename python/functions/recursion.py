def sum_rev(n):
    if n == 0:
        return
    
    sum_rev(n-1)
    print(n)


    

sum_rev(9)


# # n = 9
# # for p in n :
# #     p


# print(9%2)