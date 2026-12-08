# Hướng dẫn đưa 2 bài Crypto lên CTFd

> TÀI LIỆU BÍ MẬT DÀNH CHO BAN TỔ CHỨC. Có chứa flag. Không đăng công khai,
> không gửi cho người sẽ tham gia giải.

## Trong gói này

```
xor-warmup/
  dist/chall.py        <- file cho người chơi (upload lên CTFd)
  dist/output.txt      <- file cho người chơi (upload lên CTFd)
  challenge.yml        <- thông tin bài (dùng nếu bạn dùng ctfcli)
decrypt-db/
  challenge.yml        <- bài này không có file tải
```

## Tóm tắt 2 bài

| | Bài 1 | Bài 2 |
|---|---|---|
| Name | XOR Warmup | Giải mã cơ sở dữ liệu |
| Category | Crypto | Crypto |
| Value | 100 | 150 |
| Flag (static, case sensitive) | `CTF{W3lc0me_t0_CTF}` | `FLAG{Crypt0_i5_th3_K3y_2026}` |
| Files | chall.py, output.txt | không |
| Max attempts | để trống | 20 (tùy chọn) |
| State | Hidden tới giờ thi | Hidden tới giờ thi |

Mô tả và hint đầy đủ nằm trong `challenge.yml` của từng bài (mở bằng Notepad,
copy phần `description` và `hints`).

## Cách làm thủ công trên CTFd

1. Đăng nhập admin -> **Admin Panel -> Challenges** -> dấu **+** -> kiểu **standard**.
2. Điền Name, Category, Message (mô tả), Value theo bảng trên. **Next**.
3. Chọn **Hidden**, **Finish**.
4. Mở bài vừa tạo, dùng các tab:
   - **Files**: upload `chall.py` và `output.txt` (chỉ bài 1).
   - **Flags**: New Flag, Type `static`, Content theo bảng, Data `case_sensitive`.
   - **Hints**: thêm các hint trong `challenge.yml` (hint có `cost` thì nhập điểm trừ).
   - **Tags**: tùy chọn.
5. Làm tương tự cho bài 2.

## Cách nhanh bằng ctfcli (tùy chọn)

```
pip install ctfcli
cd <thư mục chứa xor-warmup và decrypt-db>
ctf init                      # nhập địa chỉ CTFd và Access Token
ctf challenge add xor-warmup
ctf challenge add decrypt-db
ctf challenge install
```

Token lấy ở **Admin Panel -> Settings -> Access Tokens**. Không đưa token lên GitHub.
Lệnh có thể khác chút giữa các phiên bản, xem `ctf challenge --help`.

## Kiểm tra trước khi mở bài

- [ ] Đăng nhập bằng tài khoản thường, nộp flag sai (phải báo sai), nộp flag đúng (phải báo đúng).
- [ ] Tải được `chall.py` và `output.txt`.
- [ ] Hint trừ đúng điểm.
- [ ] Xóa tài khoản thử (Admin Panel -> Users -> Delete) trước khi mở cho mọi người.
- [ ] Bài đang Hidden, đổi sang Visible đúng giờ thi.

## Lưu ý

- Chỉ upload file trong `dist/`. Tuyệt đối không upload file khác.
- Flag phải khớp từng ký tự (phân biệt hoa thường).
- Bài 2 là bài crack hash, không cần server.
