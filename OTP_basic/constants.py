from datetime import datetime

DATABASE_NAME = "otp.db"

OTP_TABLE = """
CREATE TABLE IF NOT EXISTS otp (
    Id INTEGER PRIMARY KEY AUTOINCREMENT,
    Email VARCHAR(32),
    Otp VARCHAR(6),
    Date VARCHAR(64),
    Status VARCHAR(32) DEFAULT 'Đang xác thực'
);
"""

CREATE_OTP_ENTRY = "INSERT INTO otp(Email, Otp, Date) VALUES ('{Email}','{Otp}','{Date}');"
GET_OTP_DETAILS = "SELECT * FROM otp WHERE Email='{Email}' ORDER BY Date DESC;"
UPDATE_STATUS = "UPDATE otp SET Status='{Status}' WHERE Id={Id};"

STATUS_SUCCESS = "Xác thực thành công"
STATUS_FAILED = "Xác thực thất bại"

ENTRY_NOT_FOUND = "Email Entry Not Available"
CURRENT_DATE = str(datetime.now())

SMTP_HOST = "smtp.gmail.com"
SMTP_PORT = 587

EMAIL_PATTERN = EMAIL_PATTERN = r"[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$"


EMAIL_ERROR = "Email không hợp lệ. Vui lòng nhập đúng định dạng."

EMAIL_TEMPLATE = """
<div style="font-family: Helvetica,Arial,sans-serif;line-height:2">
  <p>Hi,</p>
  <p>Cảm ơn bạn đã sử dụng dịch vụ của Hoàng Tiến. Mã OTP của bạn là:</p>
  <h2>{Otp}</h2>
  <p>Mã này có hiệu lực trong 5 phút.</p>
  <p>Trân trọng,</p>
  <p>Hoàng Tiến</p>
</div>
"""
