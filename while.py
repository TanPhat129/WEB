# in cac so tu 1 - 10
i = 0
while i < 10:
    i+=1
    print(i)
# tinh tong cac so tu 1 - n
i = 1
total = 0
n = int(input('n bang: '))
while i < n:
    total = total + i
    i+=1
print(total)

#nhap cac so den khi la so am
while True:
    n = int(input('n bang: '))
    if n < 0:
        break
    print(n)