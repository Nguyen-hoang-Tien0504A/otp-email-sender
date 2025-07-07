from OTP_basic.otpdb import Database
class OTP(Database):

    def __init__(self, Email):
        super().__init__()
        self.Email = Email

    def send_otp(self, otp):
        from email.mime.text import MIMEText
        from email.mime.multipart import MIMEMultipart
        from smtplib import SMTP
        from dotenv import dotenv_values
        from OTP_basic.constants import SMTP_HOST, SMTP_PORT, EMAIL_TEMPLATE

        config = dotenv_values(".env")

        with SMTP(SMTP_HOST, SMTP_PORT) as smtp:
            smtp.starttls()
            smtp.login(user=config.get("USER"), password=config.get("PASSKEY"))
            message = MIMEMultipart()
            message["Subject"] = "OTP Details"
            body = EMAIL_TEMPLATE.format(Otp=otp)
            message.attach(MIMEText(body, "html"))
            smtp.sendmail(config.get("USER"), self.Email, message.as_string())

        self.create_otp_entry(self.Email, otp)
