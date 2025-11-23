import random

def menu():
    print('---------------------------MENU-----------------------')
    print('1. in ra ds vừa tạo')
    print('2. in ra ds đảo ngược')
    print('3. sx ds và in ra ds vừa sx')
    print('4. tim max và vị trí cuối cùng của nó')
    print('5. đếm số lượng các ptu bằng giá trị X nhập từ bàn phím')
    print('6. in vị trí các số là số nguyên tố')
    print('7. tìm các duy nhất kh trùng lặp trong ds')
    print('8. liệt kê các giá trị xuất hiện trong mảng kèo theo ')
    cl = input('nhap: ')
    return cl
def tao_mang():
    n = int(input('nhap so ptu cua mang: '))
    lst = list()
    for i in range(n):
        x = random.randint(1, 100)
        lst.append(x)
    return lst
def in_ds(lst):
        print(lst)


if __name__ == '__main__':
    while True:
        res = menu()
        print(res)
        if res == '1':
            ds = tao_mang()
            in_ds(ds)



