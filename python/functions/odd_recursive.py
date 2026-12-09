def odd_numver(n):
    s_odd = n%2

    if s_odd == 0:
        return 
    odd_numver(n-1)
    print(n)
    
    odd_numver(9)