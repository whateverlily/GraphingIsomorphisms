def matMult2(d,n):
    cost=[[0 for i in range(n+1)] for j in range(n+1)]
    for l in range(n-1,-1,-1):
        for h in range(l+1,n+1):
            if (h-l)==1:
                cost[l][h]=0 # one matrix, so no costs
            else:
                bestCost = float('inf') # or a very large number
                for i in range(l+1,h):  
                    a=cost[l][i] # subproblem (l,i)
                    b=cost[i][h] # subproblem (i,h)
                    c=d[l]*d[i]*d[h] # cost of multiplication
                    bestCost=min(bestCost,a+b+c)
                cost[l][h]=bestCost
    print(cost)
    return cost[0][n]
matMult2([20, 2, 15, 40, 4], 4)