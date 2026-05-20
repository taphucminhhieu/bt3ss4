


count_day = 0
total_price = 0
max_bill = 0
min_bill = 0

count_day = int(input("nhập số lượng hoá đơn trong ca: "))

for day in range(1, count_day+1):
    bill_price = int(input(f"Nhập giá trị hoá đơn thứ {day}: VNĐ"))
    total_price  = total_price + count_day 
    
    # max min
    if day == 1: 
        max_bill = bill_price
        min_bill = bill_price
    else:
        if bill_price > max_bill:
            max_bill = bill_price
        if bill_price < min_bill:
            min = bill_price

print(f"--KẾT QUẢ KIỂM TOÁN CA RIKKEI STORE--")
print(f"Hoá đơn có giá trị cao nhất :{max_bill} VNĐ")
print(f"Hoá đơn có giá trị thấp nhất: {min_bill} VNĐ")
