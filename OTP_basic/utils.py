import re
import random
from OTP_basic.constants import EMAIL_PATTERN, EMAIL_ERROR
from OTP_basic.exceptions import EmailValidationError
# Tạo mã OTP ngẫu nhiên 4 chữ số
def generate_radom_otp() -> str:
    return str(random.randint(100000, 999999))
# Kiểm tra định dạng email có hợp lệ không
def validate_email_address(email: str):
    if not re.match(EMAIL_PATTERN, email):
        raise EmailValidationError(EMAIL_ERROR)
