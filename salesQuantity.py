Outlet1Sales=[10,12,15,10]
Outlet2Sales=[5,8,3,6]
Outlet3Sales=[10,12,15,10]

for i in range(4):
    print("Total for quarter",i+1 ,"is",1000*(Outlet1Sales[i]+ Outlet2Sales[i]+Outlet3Sales[i]))