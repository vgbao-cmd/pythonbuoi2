# number = float(input("Nhập một số thập phân: "))

# integer_number = int(number)

# print("Số nguyên sau khi chuyển đổi là:", integer_number)



n = int(input("Nhap mot so nguyen: "))

if n % 3 == 0 and n % 5 == 0:
    print("So vua nhap chia het cho ca 3 va 5")
elif n % 3 == 0:
    print("So vua nhap chia het cho 3")
elif n % 5 == 0:
    print("So vua nhap chia het cho 5")