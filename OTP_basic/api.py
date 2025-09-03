from flask import Flask, request, jsonify
from OTP_basic.otp import OTP
from OTP_basic.utils import validate_email_address, generate_radom_otp
from OTP_basic.constants import STATUS_SUCCESS, STATUS_FAILED
from datetime import datetime, timedelta

app = Flask(__name__)

# API gửi OTP đến email
@app.route("/send-otp", methods=["POST"])
def send_otp():
    try:
        data = request.get_json()
        Email = data.get("email")

        # Kiểm tra email hợp lệ
        validate_email_address(Email)

        # Khởi tạo OTP
        otp_instance = OTP(Email)
        otp_value = generate_radom_otp()
        otp_instance.send_otp(otp_value)

        return jsonify({"message": "OTP đã được gửi đến email", "email": Email}), 200
    except Exception as err:
        return jsonify({"error": str(err)}), 400


# API xác thực OTP
@app.route("/verify-otp", methods=["POST"])
def verify_otp():
    try:
        data = request.get_json()
        Email = data.get("email")
        user_input = data.get("otp")

        otp_instance = OTP(Email)

        # Lấy OTP mới nhất trong DB
        record = otp_instance.get_last_details_for_email(Email)
        record_id = record[0]
        db_otp = record[2]
        db_date = datetime.fromisoformat(record[3])

        # Kiểm tra hết hạn (5 phút)
        if datetime.now() - db_date > timedelta(minutes=5):
            otp_instance.update_status(record_id, STATUS_FAILED)
            return jsonify({"message": "OTP đã hết hạn"}), 400

        # So sánh OTP
        if user_input == db_otp:
            otp_instance.update_status(record_id, STATUS_SUCCESS)
            return jsonify({"message": "Xác thực thành công"}), 200
        else:
            return jsonify({"message": "OTP không đúng"}), 400
    except Exception as err:
        return jsonify({"error": str(err)}), 400


if __name__ == "__main__":
    app.run(debug=True)
