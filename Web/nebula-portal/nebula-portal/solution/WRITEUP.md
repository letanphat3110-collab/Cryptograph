# Hello Web - Writeup
Cookie `profile` là JSON mã hóa base64, không ký (không HMAC). Giải mã, đổi `role` thành `admin`, mã hóa lại rồi gửi tới `/admin` để lấy flag.
Cách sửa: dùng session có chữ ký (Flask `session` + SECRET_KEY) hoặc lưu role phía server.
