from sqlite3 import connect
from OTP_basic.constants import *
from OTP_basic.exceptions import EntryNotAvailable
from datetime import datetime

class Database:
    def __init__(self):
        # Kết nối tới cơ sở dữ liệu SQLite
        self.db = connect(DATABASE_NAME)
        self.cursor = self.db.cursor()
        self.cursor.execute(OTP_TABLE)

    def create_otp_entry(self, Email: str, Otp: str) -> None:
        """Tạo bản ghi OTP mới"""
        created_at = datetime.now().isoformat()
        self.cursor.execute(
            "INSERT INTO otp (Email, Otp, Date, Status) VALUES (?, ?, ?, ?)",
            (Email, Otp, created_at, "Đang xác thực")
        )
        self.db.commit()

    def get_last_details_for_email(self, Email: str):
        """Lấy OTP mới nhất của email"""
        result = self.cursor.execute(GET_OTP_DETAILS.format(Email=Email)).fetchone()
        if result is None:
            raise EntryNotAvailable(ENTRY_NOT_FOUND)
        return result

    def update_status(self, Id: int, Status: str) -> None:
        """Cập nhật trạng thái của OTP"""
        self.cursor.execute(UPDATE_STATUS.format(Status=Status, Id=Id))
        self.db.commit()
