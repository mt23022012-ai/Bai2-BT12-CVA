N=int(input("Nhập số nguyên n: "))
i=1
dem=0
j=1
while i**2 <= N:
    i+=1
    dem+=1
print(dem)
while j**2 <= N :
    dem+=1
    print(j**2,end=" ")
    j+=1
    