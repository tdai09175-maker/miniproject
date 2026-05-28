price = int(input('Bạn hãy nhập đơn giá:'));
quantity = int(input('Bạn hãy nhập số lượng người mua:'));
 
total_price = price * quantity;
print('Tổng tiền là:',total_price);

if(total_price > 1000000):
    total_price = (total_price*10)/100;
    print('Được giảm 10% và số tiền cần trả là:',total_price);
else:
    print('Không được giảm giá')
    print('Số tiền cần trả là:',total_price);

# Câu 2
pass_word ='123456';
user_input = input('Hãy nhập mật khẩu:');

count=0;
so_lan_nhap=0;
while True:
    
    if(user_input != '123456'):
        user_input = input('Nhập sai.Hãy nhập lại:');
    if(user_input == '123456'):
        print('Đăng nhập thành công !');
        break;
    so_lan_nhap+=1;
    if(so_lan_nhap >= 3):
        print('Nhập sai quá nhiều.');
        break;

# Câu 3

number_box = int(input('Hãy nhập vào số thùng hàng:'));
count = 0;
for box in range(1,number_box+1):
    print(f'Thùng hàng thứ {box}');
    quantity = int(input(f'Hãy nhập số lượng sản phẩm của thùng hàng thứ {box}:'));
   
    while True:
        if(quantity<0):
            quantity = int(input('Hãy nhập lại:'));
        else:
            break;
    if(quantity > 0):
        count += quantity;
        print('Tổng số thùng hàng:',count);
    if(quantity == 0):
        print('Đã kiểm tra xong!');
        break;
