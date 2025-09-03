import requests

BASE_URL = "http://127.0.0.1:5000"

# Nhập email bạn muốn gửi OTP
email_input = input("Nhập email muốn nhận OTP: ")

# 1. Gọi API gửi OTP
send_url = f"{BASE_URL}/send-otp"
data = {"email": email_input}
response = requests.post(send_url, json=data)
print("Kết quả gửi OTP:", response.status_code, response.json())

# 2. Sau khi nhận OTP trong email, nhập vào để verify
otp_value = input("Nhập OTP vừa nhận trong email: ")
verify_url = f"{BASE_URL}/verify-otp"
data = {"email": email_input, "otp": otp_value}
response = requests.post(verify_url, json=data)
print("Kết quả xác thực:", response.status_code, response.json())
