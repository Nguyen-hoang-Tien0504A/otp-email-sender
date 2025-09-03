from datetime import datetime
DATABASE_NAME = "otp.db" # Tên file cơ sở dữ liệu SQLite

OTP_TABLE = """ 
CREATE TABLE IF NOT EXISTS otp (
    Id INTEGER PRIMARY KEY AUTOINCREMENT,
    Email VARCHAR(32),
    Otp VARCHAR(6),
    Date VARCHAR(64),
    Status VARCHAR(32) DEFAULT 'Đang xác thực'
);
""" # Câu lệnh SQL tạo bảng otp nếu chưa có
# Câu lệnh thêm bản ghi OTP
CREATE_OTP_ENTRY = "INSERT INTO otp(Email, Otp, Date) VALUES ('{Email}','{Otp}','{Date}');"
# Câu lệnh lấy OTP mới nhất theo email
GET_OTP_DETAILS = "SELECT * FROM otp WHERE Email='{Email}' ORDER BY Date DESC;"
# Câu lệnh cập nhật trạng thái OTP
UPDATE_STATUS = "UPDATE otp SET Status='{Status}' WHERE Id={Id};"
# Các trạng thái
STATUS_SUCCESS = "Xác thực thành công"
STATUS_FAILED = "Xác thực thất bại"
STATUS_EXPIRED = "Hết hạn"
# Thông báo lỗi khi không tìm thấy email
ENTRY_NOT_FOUND = "Email Entry Not Available"
# Lấy ngày hiện tại
CURRENT_DATE = str(datetime.now())

SMTP_HOST = "smtp.gmail.com"
SMTP_PORT = 587
#kiểm tra email hợp lệ
EMAIL_PATTERN = EMAIL_PATTERN = r"[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$"
EMAIL_ERROR = "Email không hợp lệ. Vui lòng nhập đúng định dạng."
#Giao diện email gửi đến người dùng, dùng định dạng HTML
EMAIL_TEMPLATE = """
<div style="font-family: Helvetica,Arial,sans-serif;min-width:1000px;overflow:auto;line-height:2">
  <div style="margin:50px auto;width:70%;padding:20px 0">
    <div style="border-bottom:1px solid #eee">
      <a href="" style="font-size:1.4em;color: #00466a;text-decoration:none;font-weight:600">Hoàng Tiến</a>
    </div>
    <p style="font-size:1.1em">Xin chào,</p>
    <p>Sử dụng OTP sau để hoàn tất thủ tục Đăng ký của bạn. OTP có hiệu lực trong 5 phút</p>
    <h2 style="background: #00466a;margin: 0 auto;width: max-content;padding: 0 10px;color: #fff;border-radius: 4px;">{Otp}</h2>
    <hr style="border:none;border-top:1px solid #eee" />
    <div style="float:right;padding:8px 0;color:#aaa;font-size:0.8em;line-height:1;font-weight:300">
      <p>Hoàng Tiến</p>
    </div>
  </div>
</div>
""" 
