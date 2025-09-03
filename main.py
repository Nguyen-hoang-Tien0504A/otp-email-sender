from OTP_basic.otp import OTP
from OTP_basic.utils import validate_email_address, generate_radom_otp
from OTP_basic.constants import STATUS_SUCCESS, STATUS_FAILED
from datetime import datetime, timedelta

def main():
    while True:
        Email = input("Nhập Email của bạn (hoặc nhấn 0 để thoát): ").strip()
        if Email == "0":
            print("...")
            break

        try:
            validate_email_address(Email)  # Kiểm tra định dạng email
            otp_instance = OTP(Email)
            otp_value = generate_radom_otp()
            otp_instance.send_otp(otp_value)

            while True:
                user_input = input("Nhập mã OTP bạn nhận được (hoặc nhấn 0 để hủy): ").strip()
                if user_input == "0":
                    print("Hủy xác thực.")
                    break

                # Lấy OTP cuối cùng từ DB để so sánh
                record = otp_instance.get_last_details_for_email(Email)
                record_id = record[0]       # ID bản ghi
                db_otp = record[2]          # Giá trị OTP
                db_date = datetime.fromisoformat(record[3])  # parse ISO datetime

                # Kiểm tra hết hạn (5 phút)
                if datetime.now() - db_date > timedelta(minutes=5):
                    print("OTP đã hết hạn. Vui lòng yêu cầu OTP mới.")
                    otp_instance.update_status(record_id, STATUS_FAILED)
                    break

                # So sánh OTP
                if user_input == db_otp:
                    print("Xác thực thành công!")
                    otp_instance.update_status(record_id, STATUS_SUCCESS)
                    break
                else:
                    print("OTP không đúng, thử lại.")

            print("...")

        except Exception as err:
            print("Ngoại lệ xảy ra:", err)
            print("...")

if __name__ == "__main__":
    main()
