""" 
1. Phân tích Input / Output
Input :
    Số lượng phiếu đăng ký
    Mỗi lượt nhập là một chuỗi văn bản dạng thô, các phần phân tách nhau bằng dấu |.
Output :.
    Mã xác nhận tự động sinh theo công thức: [Mã học viên chuẩn hóa]_[Tên khóa học viết hoa liền nhau cách bằng dấu gạch ngang].
    Các thông báo bẫy lỗi tiếng Việt tương ứng cho từng trường hợp Edge Cases.
2. Đề xuất giải pháp xử lý Edge Cases :
Bẫy 1 ): Dùng ép kiểu  int(). Nếu số lượng < 0, in thông báo "Số lượng phiếu đăng ký không hợp lệ" và kết thúc chương trình ngay lập tức bằng câu lệnh break.
Bẫy 2 : Sử dụng phương thức .split('|'). Kiểm tra nếu độ dài danh sách thu được không bằng 4, in thông báo "Dữ liệu đăng ký không hợp lệ. Bỏ qua phiếu này" và dùng lệnh continue để chuyển sang lượt nhập tiếp theo
.Bẫy 3: Sau khi loại bỏ khoảng trắng hai đầu, nếu chuỗi email không chứa ký tự @, báo lỗi "Email không hợp lệ. Bỏ qua phiếu này" và bỏ qua.
Bẫy 4 : Sau khi chuẩn hóa viết hoa, nếu độ dài mã học viên nhỏ hơn hoặc bằng 5 ký tự, báo lỗi "Mã học viên không hợp lệ. Bỏ qua phiếu này" và bỏ qua.
"""
while True:
    print("===== HỆ THỐNG XỬ LÝ PHIẾU ĐĂNG KÝ HỌC VIÊN =====")

    input_quantity = input("Nhập số lượng phiếu đăng ký cần xử lý: ").strip()

    if input_quantity.isdigit() == False:
        print("Số lượng phiếu đăng ký không hợp lệ")
        print("Chương trình kết thúc.")
        break

    if total_tickets <= 0:
        print("Số lượng phiếu đăng ký không hợp lệ")
        print("Chương trình kết thúc.")
        break

    for current_index in range(total_tickets):
        print("\n--- Nhập dữ liệu cho phiếu thứ", current_index + 1, "---")
        raw_ticket_data = input(
            "Nhập chuỗi thông tin (Họ tên | Khóa học | Mã HV | Email): "
        )
        split_fields = raw_ticket_data.split("|")

        if len(split_fields) != 4:
            print("Dữ liệu đăng ký không hợp lệ. Bỏ qua phiếu này")
            continue

        student_name = split_fields[0].strip().title()
        course_name = split_fields[1].strip().title()
        student_code = split_fields[2].strip().upper()
        student_email = split_fields[3].strip().lower()

        if "@" not in student_email:
            print("Email không hợp lệ. Bỏ qua phiếu này")
            continue

        if len(student_code) <= 5:
            print("Mã học viên không hợp lệ. Bỏ qua phiếu này")
            continue

        course_code_format = course_name.upper()
        course_code_format = course_code_format.replace(" ", "-")
        confirmation_code = student_code + "_" + course_code_format

        print("\n===== PHIẾU ĐĂNG KÝ ĐÃ CHUẨN HÓA =====")
        print("Học viên:    ", student_name)
        print("Khóa học:    ", course_name)
        print("Mã học viên: ", student_code)
        print("Email:       ", student_email)
        print("Mã xác nhận: ", confirmation_code)

    print("\n[Hệ thống]: Đã xử lý xong toàn bộ các phiếu đăng ký.")
    break