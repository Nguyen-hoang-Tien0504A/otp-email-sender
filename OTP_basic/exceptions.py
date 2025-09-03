# File: exceptions.py
# Ngoại lệ nếu không tìm thấy email
class EntryNotAvailable(Exception):
    pass
# Ngoại lệ khi email sai định dạng
class EmailValidationError(Exception):
    pass