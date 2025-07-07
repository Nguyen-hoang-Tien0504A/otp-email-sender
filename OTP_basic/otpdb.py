from sqlite3 import connect
from OTP_basic.constants import *
from OTP_basic.exceptions import EntryNotAvailable

class Database:
    def __init__(self):
        self.db = connect(DATABASE_NAME)
        self.cursor = self.db.cursor()
        self.cursor.execute(OTP_TABLE)

    def create_otp_entry(self, Email: str, Otp: str) -> None:
        self.cursor.execute(CREATE_OTP_ENTRY.format(Email=Email, Otp=Otp, Date=CURRENT_DATE))
        self.db.commit()

    def get_last_details_for_email(self, Email: str):
        result = self.cursor.execute(GET_OTP_DETAILS.format(Email=Email)).fetchone()
        if result is None:
            raise EntryNotAvailable(ENTRY_NOT_FOUND)
        return result

    def update_status(self, Id: int, Status: str) -> None:
        self.cursor.execute(UPDATE_STATUS.format(Status=Status, Id=Id))
        self.db.commit()
