array = [8,3,7,10,2,1,6,9]

temp = None

for j in range(len(array)-1):
 while array[j] > array[j+1]:
     for i in range(len(array)-1):
         if array[i] > array[i+1]:
             temp = array[i]
             array[i] = array[i+1]
             array[i+1] = temp
             print(array)

