# Vì sao student_name.strip() không làm thay đổi trực tiếp biến student_name?
# không thể thay đổi trực tiếp biến student_name vì phương thức strip()
# Vì sao student_name.title() không tạo ra kết quả "Nguyen Van A" trong chương trình hiện tại?
#không thể thay đổi trực tiếp biến student_name vì phương thức tile()
# Vì sao student_code.upper() không làm mã học viên chuyển thành chữ hoa?
# không thể thay đổi trực tiếp biến student_name vì phương thức .upper() trả về chuỗi mới nhưng không thay đổi chuỗi gốc.
# Vì sao email.lower() không làm email chuyển thành chữ thường?
# không thể thay đổi trực tiếp biến student_name vì phương thức .lower() trả về chuỗi mới nhưng không thay đổi chuỗi gốc.
# Muốn các phương thức xử lý chuỗi có hiệu lực, cần làm gì?

student_name = "  nguYEn vAn a  "
student_code = "  rk-001-python  "
email = "  Student01@GMAIL.COM  "

student_name = student_name.strip().title()
student_code = student_code.strip().upper()
email = email.strip().lower()

print("Họ tên:", student_name)
print("Mã học viên:", student_code)
print("Email:", email)