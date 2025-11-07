n = int(input("How many fibbonaci numbers do you want?"))

n1 = 0
n2=1

for i in range(n):
    print(n1)
    n1,n2 = n2, n1 + n2
