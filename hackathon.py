list_product = [
    {"product_id": "SP001",
     "name_product": "Chuot khong day logitech",
     "price": 25000,
     "stock": 15,
     "safety_stock": 20,
     "total_price": 3750000,
     "status": "Cảnh báo"}
]
def display_product():
    if len(list_product) == 0 :
        print("Danh sách đang rỗng!! ")
        return
    print("-"*150)
    print(f"{'QUẢN LÝ KHO HÀNG':^150}")
    print("-"*150)
    print(f"{'Mã SP':<10}  |  {'Tên sản phẩm':<30}  |  {'Giá':<10}  |  {'Số lượng tồn kho':<20}  |  {'Tồn kho tối thiểu':<20}  |  {'Tổng giá trị':<15}  |  {'Trạng thái':<20}")
    for prd in list_product:
        print(f"{prd['product_id']:<10}  |  {prd['name_product']:<30}  |  {prd['price']:<10}  |  {prd['stock']:<20}  |  {prd['safety_stock']:<20}  |  {prd['total_price']:<15}  |  {prd['status']:<20}")
    print("-"*150)

def add_product():

    while True:
        new_id = input("Nhập vào ID cần thêm: ").strip()
        for prd in list_product:
            if new_id.lower() == prd["product_id"].lower():
                print("Mã SP đã tồn tại !!")
                return
        if new_id == "":
            print("Không được để trống , hãy nhập lại!")
            continue
        break
    while True: 
        new_name = input("Nhập tên cần thêm: ").strip()
        if new_name =="":
            print("Không được để trống , hãy nhập lại!")
            continue
        break
    while True:
        try :
            new_price = int(input("Mời bạn nhập vào giá tiền: "))
        except ValueError:
            print("Bạn đã nhập sai , vui lòng nhập lại ")
            continue
        if new_price < 0 :
            print("Phải nhập số nguyên dương ! , nhập lại ")
            continue
        
        break
    while True:
        try :
            new_stock = int(input("Mời bạn nhập vào số lượng tồn kho: "))
        except ValueError:
            print("Bạn đã nhập sai , vui lòng nhập lại ")
            continue
        if new_stock < 0 :
            print("Phải nhập số nguyên dương ! , nhập lại ")
            continue
        
        break
    while True:
        try :
            new_safety_stock = int(input("Mời bạn nhập vào số lượng tồn kho tối thiểu: "))
        except ValueError:
            print("Bạn đã nhập sai , vui lòng nhập lại ")
            continue
        if new_safety_stock < 0 :
            print("Phải nhập số nguyên dương ! , nhập lại ")
            continue
        
        break
    new_total_price = new_price * new_stock 
    new_status = status_classification(new_stock , new_safety_stock)

    new_list = {
        "product_id": new_id,
     "name_product": new_name,
     "price": new_price,
     "stock": new_stock,
     "safety_stock": new_safety_stock,
     "total_price": new_total_price,
     "status": new_status
    }

    list_product.append(new_list)
    print("Thêm vào thành công !!")
    
def update_product():

    if len(list_product) == 0 :
        print("Danh sách đang rỗng!! ")
        return
    while True: 
        update = input("Nhập vào ID cần cập nhật: ").strip().lower()
        if update == "":
            print("KHông được bỏ trống , nhập lại")
            continue
        break
    for prd in list_product:
        if prd["product_id"].lower() == update :
            while True:
                try :
                    prd["price"] = int(input("Mời bạn nhập vào giá tiền: "))
                except ValueError:
                    print("Bạn đã nhập sai , vui lòng nhập lại ")
                    continue
                if prd["price"] < 0 :
                    print("Phải nhập số nguyên dương ! , nhập lại ")
                    continue
                
                break
            while True:
                try :
                    prd["stock"] = int(input("Mời bạn nhập vào số lượng tồn kho: "))
                except ValueError:
                    print("Bạn đã nhập sai , vui lòng nhập lại ")
                    continue
                if prd["stock"] < 0 :
                    print("Phải nhập số nguyên dương ! , nhập lại ")
                    continue
                
                break
            while True:
                try :
                    prd["safety_stock"] = int(input("Mời bạn nhập vào số lượng tồn kho tối thiểu: "))
                except ValueError:
                    print("Bạn đã nhập sai , vui lòng nhập lại ")
                    continue
                if prd["safety_stock"] < 0 :
                    print("Phải nhập số nguyên dương ! , nhập lại ")
                    continue
                break
            prd["total_price"] = prd["price"] * prd["safety_stock"]
            prd["status"]  = status_classification(prd["stock"] , prd["safety_stock"])
            for prd in list_product:
                print(f"{prd['product_id']:<10}  |  {prd['name_product']:<30}  |  {prd['price']:<10}  |  {prd['stock']:<20}  |  {prd['safety_stock']:<20}  |  {prd['total_price']:<15}  |  {prd['status']:<20}")
                print("-"*150)
        break
    else:
        print("Không tìm thấy ID sản phẩm ")
        return

def delete_product():
    if len(list_product) == 0 :
        print("Danh sách đang rỗng!! ")
        return
    while True: 
        delete = input("Nhập vào ID SP bạn cần xoá: ").strip()
        if delete == "":
            print("KHông được bỏ trống , nhập lại !")
            continue
        break
    for prd in list_product:
        if delete.lower() == prd["product_id"].lower():
            while True:
                sure = input("Bạn có chắc muốn xoá sản phẩm khỏi danh mục (Y/N): ").strip().upper()
                if sure == "" :
                    print("Không được bỏ trống , nhập lại")
                    continue
                elif sure !=  'Y' and sure != 'N':
                    print("Bạn đã nhập sai yêu cầu , nhập lại ")
                elif sure == 'Y': 
                    list_product.remove(prd)
                    print("Đã xoá thành công !! ")
                    return
                else :
                    print("Đã huỷ chức năng xoá !! ")
        else: 
            print("KHông tìm thấy sản phẩm")


def list_status():
    status = {
        "Hết hàng": 0 ,
        "Cảnh báo (Cần nhập hàng)":0,
        "An toàn":0,
        "Quá tải (Thặng dư)":0
    }
    for prd in list_product:
        form = prd.get('status',"")

        if prd["status"] in status :
            status[form] += 1 

    print("=== Thống kê trạng thái ===")
    for status, quantity in status.items():
        print(f"{status}: {quantity} ")

def status_classification(stock,safety_stock):
    if stock == 0 :
        return "Hết hàng"
    elif stock < safety_stock :
        return "Cảnh báo (Cần nhập hàng)"
    elif stock >= safety_stock and stock < safety_stock*3 :
        return "An toàn"
    else: 
        return "Quá tải (Thặng dư)"
    
def auto_status():
    if len(list_product) == 0 :
        print("Danh sách đang rỗng!! ")
        return
    for prd in list_product:
        prd["status"] = status_classification(prd["stock"] , prd["safety_stock"])
        print("Đã tự động cập nhật trạn thái thành công !! ")
    
while True:
    print("="*50)
    print("             QUẢN LÝ KHO HÀNG                ")
    print("="*50)
    print("""
1. Hiển thị danh sách kho hàng
2. Khai báo sản phẩm mới
3. Cập nhật số lượng và giá vốn
4. Xoá sản phẩm khỏi danh mục
5. Tìm kiếm sản phẩm
6. Thống kê trạng thái kho hàng
7. Phân loại trạng thái tự động 
8. Thoát chương trình
""")
    while True:
        choice = input("Nhập vào chức năng bạn cần xử lý (1-8): ").strip()
        if choice == "" :
            print("Không được để trống , hãy nhập lại!")
            continue
        match choice:
            case '1':
                display_product()
            case '2':
                add_product()
            case '3':
                update_product()
            case '4':
                delete_product()
            case '5':
                pass
            case '6':
                list_status()
            case '7':
                auto_status()
            case '8':
                print("Cảm ơn bạn đã sử dụng chương trình !!")
                break
            case _:
                print("Bạn đã nhập sai , vui lòng nhập lại!!")
                continue