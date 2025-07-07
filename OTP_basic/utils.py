import re
import random
from OTP_basic.constants import EMAIL_PATTERN, EMAIL_ERROR
from OTP_basic.exceptions import EmailValidationError

def generate_radom_otp() -> str:
    return str(random.randint(1000, 9999))

def validate_email_address(email: str):
    if not re.match(EMAIL_PATTERN, email):
        raise EmailValidationError(EMAIL_ERROR)
