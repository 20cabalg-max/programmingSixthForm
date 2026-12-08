def gridCreation(first,second):
    grid=[["X" for i in range(4)] for j in range(6)]
    grid[first][second]="O"
    for i in range(len(grid)):
        for j in range(len(grid[i])):
            print(grid[i][j], end = "  ")
        if j == len(grid[i])-1:
            print()

gridCreation(5,3)
        