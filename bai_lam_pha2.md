# BÀI LÀM PHA 2 – HACKATHON 01

- **Mã đề:** 10
- **Họ tên:*Đoàn Thị MInh Anh*
- **Lớp:*HCM_KS25_CNTT5*
- **Link repository:*https://github.com/minhanh-Jnz01/HCM_KS25_CNTT5_CTDL-GT_H01*
- **Công cụ AI đã dùng (ChatGPT/Claude/Gemini):*ChatGPT*
- **Link trò chuyện (Share), mỗi cuộc trò chuyện một dòng:*https://chatgpt.com/share/6b2351b3-2b08-83ec-afb4-e5739b9df744*

## 4.6. Máy rời hàng chờ

> Chấm trực tiếp trên file phonedoc/hang_doi.py (phương thức roi_hang).

- [x] roi_hang

## 4.7. Kiểm thử roi_hang với pytest

> Hai hàm test chấm trực tiếp trên file phonedoc/test_roi_hang.py.

### Kết quả chạy python -m pytest -q test_roi_hang.py

```text
2 passed in 0.03s

```

## 4.8. Kiểm chứng và phân tích

### a) Kết quả chạy python kiem_chung.py

```text
TH1. Hàng rỗng, gọi roi_hang("BH-111")
   roi_hang trả False; to_list() = []; size() = 0; head is None: True; tail is None: True
TH2. Hàng chỉ có BH-111, máy đó rời hàng
   roi_hang trả True; to_list() = []; size() = 0; head is None: True; tail is None: True
TH3. Hàng BH-111, BH-222, BH-333; máy cuối rời hàng, sau đó thêm BH-444
   roi_hang trả True; to_list() = ['BH-111', 'BH-222']; size() = 2; head is None: False; tail is None: False
   Sau khi thêm BH-444: to_list() = ['BH-111', 'BH-222', 'BH-444']; size() = 3; head is None: False; tail is None: False
TH4. Hàng BH-111, BH-222; gọi roi_hang("BH-999") (không có trong hàng)
   roi_hang trả False; to_list() = ['BH-111', 'BH-222']; size() = 2; head is None: False; tail is None: False

```

| Trường hợp | Đúng/Sai so với Mục 4.6 | Nếu Sai: chỗ sai |
|---|---|---|
| TH1. Hàng rỗng, gọi `roi_hang("BH-111")` | Đúng | Không có |
| TH2. Hàng chỉ có 1 máy BH-111, máy đó rời hàng | Đúng | Không có |
| TH3. Hàng BH-111, BH-222, BH-333; máy cuối rời hàng, sau đó thêm BH-444 | Đúng | Không có |
| TH4. Hàng BH-111, BH-222; gọi `roi_hang("BH-999")` (mã không có trong hàng) | Đúng | Không có |

### b) Độ phức tạp của roi_hang

| Bước | Độ phức tạp (xấu nhất) | Lý do (một câu) |
|---|---|---|
| Tìm node có giá trị value | O(n) | Phải duyệt lần lượt các node từ đầu hàng đến cuối hàng để tìm giá trị cần xóa. |
| Gỡ node khỏi hàng (đã biết node đó và node đứng trước) | O(1) | Chỉ cần cập nhật liên kết giữa các node và cập nhật head, tail nếu cần. |

**Đổi sang danh sách liên kết đôi, độ phức tạp của cả roi_hang có giảm không? Vì sao?**

Không giảm, độ phức tạp vẫn là O(n) vì vẫn phải duyệt hàng để tìm node có giá trị value. Danh sách liên kết đôi chỉ giúp việc gỡ node nhanh hơn khi đã biết node cần xóa, không làm giảm thời gian tìm kiếm.
