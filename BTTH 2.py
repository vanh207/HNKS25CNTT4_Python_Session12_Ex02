# (1) Phân tích và thiết kế giải pháp

# Phân tích Input/Output:
# - Chức năng 1: Input: không | Output: danh sách sổ tiết kiệm
# - Chức năng 2: Input: mã sổ, tên KH, số tiền, kỳ hạn, lãi suất | Output: thêm sổ mới
# - Chức năng 3: Input: mã sổ, thông tin mới | Output: cập nhật sổ (chỉ active)
# - Chức năng 4: Input: mã sổ | Output: đổi trạng thái thành closed
# - Chức năng 5: Input: mã sổ | Output: tiền lãi và tổng tiền đến hạn
# - Chức năng 6: Input: mã sổ, số tháng thực gửi | Output: tiền lãi thực nhận
# - Chức năng 7: Input: không | Output: thoát chương trình

# Đề xuất giải pháp:
# - Dùng vòng lặp while True để hiển thị menu liên tục
# - Dùng input().strip() để chuẩn hóa dữ liệu nhập
# - Dùng .isdigit() để kiểm tra số nguyên
# - Dùng vòng lặp for để tìm kiếm sổ theo mã
# - Chỉ thao tác trên sổ có status "active" cho các chức năng 3,5,6

# Thiết kế thuật toán:
"""
BẮT ĐẦU
    Khởi tạo saving_accounts với 2 sổ mẫu
    
    LẶP:
        HIỂN THỊ menu
        Nhập lựa_chọn
        
        NẾU lựa_chọn == "1":
            NẾU saving_accounts rỗng:
                In "Danh sách sổ tiết kiệm hiện đang trống"
            ELSE:
                Duyệt từng sổ, in thông tin
                
        NẾU lựa_chọn == "2":
            Nhập mã_sổ -> strip() -> upper()
            Kiểm tra mã trùng
            Nhập tên_KH -> strip(), kiểm tra không rỗng
            Nhập số_tiền -> kiểm tra số nguyên dương
            Nhập kỳ_hạn -> kiểm tra số nguyên dương
            Nhập lãi_suất -> kiểm tra số thực > 0
            NẾU hợp lệ: thêm sổ mới, status="active"
            
        NẾU lựa_chọn == "3":
            Nhập mã_sổ -> strip() -> upper()
            Tìm sổ, kiểm tra tồn tại và status="active"
            Nhập thông tin mới, kiểm tra dữ liệu hợp lệ
            Cập nhật thông tin
            
        NẾU lựa_chọn == "4":
            Nhập mã_sổ -> strip() -> upper()
            Tìm sổ, kiểm tra tồn tại
            Cập nhật status = "closed"
            
        NẾU lựa_chọn == "5":
            Nhập mã_sổ -> strip() -> upper()
            Tìm sổ, kiểm tra tồn tại và status="active"
            Tính tiền_lãi = balance * interest_rate/100 * term_months/12
            In kết quả
            
        NẾU lựa_chọn == "6":
            Nhập mã_sổ -> strip() -> upper()
            Tìm sổ, kiểm tra tồn tại và status="active"
            Nhập số_tháng_thực_gửi -> kiểm tra nguyên dương
            NẾU số_tháng_thực_gửi < term_months:
                lãi_suất_áp_dụng = 0.5
            ELSE:
                lãi_suất_áp_dụng = interest_rate
            Tính tiền_lãi
            In kết quả
                
        NẾU lựa_chọn == "7":
            In "Thoát chương trình"
            THOÁT
            
        NẾU lựa_chọn không phải 1-7:
            In "Lựa chọn không hợp lệ"
KẾT THÚC
"""

# (2) Triển khai code

saving_accounts = [
    {
        "account_id": "STK001",
        "customer_name": "Nguyễn Văn An",
        "balance": 50000000,
        "term_months": 6,
        "interest_rate": 6.5,
        "status": "active"
    },
    {
        "account_id": "STK002",
        "customer_name": "Trần Thị Bình",
        "balance": 120000000,
        "term_months": 12,
        "interest_rate": 7.2,
        "status": "active"
    }
]

while True:
    print("\n===== HỆ THỐNG QUẢN LÝ TÀI KHOẢN TIẾT KIỆM TECHBANK =====")
    print("1. Xem danh sách sổ tiết kiệm")
    print("2. Mở sổ tiết kiệm mới")
    print("3. Cập nhật thông tin sổ tiết kiệm")
    print("4. Tất toán sổ tiết kiệm")
    print("5. Tính lãi dự kiến khi đến hạn")
    print("6. Kiểm tra điều kiện rút trước hạn")
    print("7. Thoát chương trình")
    print("=" * 70)
    
    choice = input("Nhập lựa chọn của bạn: ")
    
    if choice == "1":
        if len(saving_accounts) == 0:
            print("\nDanh sách sổ tiết kiệm hiện đang trống")
        else:
            print("\nDanh sách sổ tiết kiệm:")
            for i in range(len(saving_accounts)):
                so = saving_accounts[i]
                print(f"{i+1}. Mã sổ: {so['account_id']} | Khách hàng: {so['customer_name']} | Số tiền gửi: {so['balance']} | Kỳ hạn: {so['term_months']} tháng | Lãi suất: {so['interest_rate']}%/năm | Trạng thái: {so['status']}")
    
    elif choice == "2":
        print("\n--- MỞ SỔ TIẾT KIỆM MỚI ---")
        
        ma_so = input("Nhập mã sổ tiết kiệm: ")
        ma_so = ma_so.strip()
        ma_so = ma_so.upper()
        
        kiem_tra_trung = False
        for so in saving_accounts:
            if so["account_id"] == ma_so:
                kiem_tra_trung = True
                break
        
        if kiem_tra_trung:
            print("Mã sổ tiết kiệm đã tồn tại!")
            continue
        
        ten_kh = input("Nhập tên khách hàng: ")
        ten_kh = ten_kh.strip()
        if ten_kh == "":
            print("Tên khách hàng không được để trống")
            continue
        
        so_tien_str = input("Nhập số tiền gửi: ")
        if so_tien_str.isdigit():
            so_tien = int(so_tien_str)
        else:
            so_tien = -1
        
        ky_han_str = input("Nhập kỳ hạn gửi theo tháng: ")
        if ky_han_str.isdigit():
            ky_han = int(ky_han_str)
        else:
            ky_han = -1
        
        if so_tien <= 0 or ky_han <= 0:
            print("Số tiền gửi hoặc kỳ hạn không hợp lệ")
            continue
        
        lai_suat_str = input("Nhập lãi suất năm: ")
        
        lai_suat_hop_le = True
        for ky_tu in lai_suat_str:
            if not (ky_tu.isdigit() or ky_tu == '.'):
                lai_suat_hop_le = False
                break
        
        if not lai_suat_hop_le:
            print("Lãi suất không hợp lệ!")
            continue
        
        lai_suat = float(lai_suat_str)
        
        if lai_suat <= 0:
            print("Lãi suất không hợp lệ!")
            continue
        
        so_moi = {
            "account_id": ma_so,
            "customer_name": ten_kh,
            "balance": so_tien,
            "term_months": ky_han,
            "interest_rate": lai_suat,
            "status": "active"
        }
        saving_accounts.append(so_moi)
        print("Mở sổ tiết kiệm thành công!")
    
    elif choice == "3":
        print("\n--- CẬP NHẬT THÔNG TIN SỔ TIẾT KIỆM ---")
        
        ma_so = input("Nhập mã sổ tiết kiệm cần cập nhật: ")
        ma_so = ma_so.strip()
        ma_so = ma_so.upper()
        
        tim_thay = False
        vi_tri = -1
        for i in range(len(saving_accounts)):
            if saving_accounts[i]["account_id"] == ma_so:
                tim_thay = True
                vi_tri = i
                break
        
        if not tim_thay:
            print("Không tìm thấy mã sổ tiết kiệm!")
            continue
        
        if saving_accounts[vi_tri]["status"] != "active":
            print("Không thể cập nhật sổ tiết kiệm đã tất toán!")
            continue
        
        ten_moi = input("Nhập tên khách hàng mới: ")
        ten_moi = ten_moi.strip()
        if ten_moi == "":
            print("Tên khách hàng không được để trống")
            continue
        
        so_tien_str = input("Nhập số tiền gửi mới: ")
        if so_tien_str.isdigit():
            so_tien_moi = int(so_tien_str)
        else:
            so_tien_moi = -1
        
        ky_han_str = input("Nhập kỳ hạn mới theo tháng: ")
        if ky_han_str.isdigit():
            ky_han_moi = int(ky_han_str)
        else:
            ky_han_moi = -1
        
        if so_tien_moi <= 0 or ky_han_moi <= 0:
            print("Số tiền gửi hoặc kỳ hạn không hợp lệ")
            continue
        
        lai_suat_str = input("Nhập lãi suất năm mới: ")
        
        lai_suat_hop_le = True
        for ky_tu in lai_suat_str:
            if not (ky_tu.isdigit() or ky_tu == '.'):
                lai_suat_hop_le = False
                break
        
        if not lai_suat_hop_le:
            print("Lãi suất không hợp lệ!")
            continue
        
        lai_suat_moi = float(lai_suat_str)
        
        if lai_suat_moi <= 0:
            print("Lãi suất không hợp lệ!")
            continue
        
        saving_accounts[vi_tri]["customer_name"] = ten_moi
        saving_accounts[vi_tri]["balance"] = so_tien_moi
        saving_accounts[vi_tri]["term_months"] = ky_han_moi
        saving_accounts[vi_tri]["interest_rate"] = lai_suat_moi
        print("Cập nhật thông tin thành công!")
    
    elif choice == "4":
        print("\n--- TẤT TOÁN SỔ TIẾT KIỆM ---")
        
        ma_so = input("Nhập mã sổ tiết kiệm cần tất toán: ")
        ma_so = ma_so.strip()
        ma_so = ma_so.upper()
        
        tim_thay = False
        for i in range(len(saving_accounts)):
            if saving_accounts[i]["account_id"] == ma_so:
                tim_thay = True
                saving_accounts[i]["status"] = "closed"
                print("Tất toán thành công!")
                break
        
        if not tim_thay:
            print("Không tìm thấy mã sổ tiết kiệm!")
    
    elif choice == "5":
        print("\n--- TÍNH LÃI DỰ KIẾN KHI ĐẾN HẠN ---")
        
        ma_so = input("Nhập mã sổ tiết kiệm cần tính lãi: ")
        ma_so = ma_so.strip()
        ma_so = ma_so.upper()
        
        tim_thay = False
        for so in saving_accounts:
            if so["account_id"] == ma_so:
                tim_thay = True
                if so["status"] != "active":
                    print("Không thể thao tác với sổ tiết kiệm đã tất toán!")
                    break
                
                tien_lai = so["balance"] * so["interest_rate"] / 100 * so["term_months"] / 12
                tong_tien = so["balance"] + tien_lai
                print(f"Tiền lãi dự kiến: {int(tien_lai)}")
                print(f"Tổng tiền nhận khi đến hạn: {int(tong_tien)}")
                break
        
        if not tim_thay:
            print("Không tìm thấy mã sổ tiết kiệm!")
    
    elif choice == "6":
        print("\n--- KIỂM TRA ĐIỀU KIỆN RÚT TRƯỚC HẠN ---")
        
        ma_so = input("Nhập mã sổ tiết kiệm cần kiểm tra: ")
        ma_so = ma_so.strip()
        ma_so = ma_so.upper()
        
        tim_thay = False
        for so in saving_accounts:
            if so["account_id"] == ma_so:
                tim_thay = True
                if so["status"] != "active":
                    print("Không thể thao tác với sổ tiết kiệm đã tất toán!")
                    break
                
                so_thang_str = input("Nhập số tháng thực gửi: ")
                if so_thang_str.isdigit():
                    so_thang = int(so_thang_str)
                else:
                    so_thang = -1
                
                if so_thang <= 0:
                    print("Số tháng thực gửi không hợp lệ!")
                    break
                
                if so_thang < so["term_months"]:
                    lai_suat_ap_dung = 0.5
                    print("Khách hàng rút trước hạn! Áp dụng lãi suất 0.5%/năm")
                else:
                    lai_suat_ap_dung = so["interest_rate"]
                    print("Khách hàng đủ điều kiện hưởng lãi đúng hạn")
                
                tien_lai = so["balance"] * lai_suat_ap_dung / 100 * so_thang / 12
                tong_tien = so["balance"] + tien_lai
                print(f"Tiền lãi thực nhận: {int(tien_lai)}")
                print(f"Tổng tiền thực nhận: {int(tong_tien)}")
                break
        
        if not tim_thay:
            print("Không tìm thấy mã sổ tiết kiệm!")
    
    elif choice == "7":
        print("Thoát chương trình. Cảm ơn đã sử dụng dịch vụ!")
        break
    
    else:
        print("Lựa chọn không hợp lệ, vui lòng nhập lại")