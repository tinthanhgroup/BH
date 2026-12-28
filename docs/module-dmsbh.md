# Module 2.6 Đối chiếu DMS bán hàng (`dms_bh.html`)

Thêm 28/12/2026 (anh Khanh). Sub-tab 2.6 của tab 2, quyền `dms`: **chỉ Admin** (`_isAdmin`), khóa client-side như các tab khác. Link `#dms`.

## Mục đích

Admin bán hàng vẫn nhập tay DATA TỔNG / ĐƠN HÀNG (đặt hàng, đổi màu, thanh toán, hủy cần người chịu trách nhiệm). Trang này dùng dữ liệu tự tải từ DMS bán hàng HTV để kiểm tra:

| STT | Giai đoạn | Nội dung |
|---|---|---|
| 1 | Báo cáo riêng | Dữ liệu DMS trình bày riêng, không dùng `data.json` |
| 2 | Đối chiếu với BH | So với DATA TỔNG / ĐƠN HÀNG theo số khung, số đơn hàng; dòng lệch là việc admin xem lại |
| 3 | Tự động hóa một phần | Phần khớp ổn định thì tự cập nhật, bắt đầu với LXX |

Làm trước với tài khoản DMS Phú Yên. Script tải đặt ở Project A (cùng cách với DMS dịch vụ: `13. DV - Master Data/DMS tu dong/`), chạy trên máy phụ vì DMS chỉ vào được từ mạng công ty.

## Dữ liệu `dms_bh.json`

Chưa có file thì trang hiện "Chưa có dữ liệu" và lộ trình. Trang không biết trước các cột của DMS: script ghi theo cấu trúc chung, thêm mục mới không cần sửa giao diện.

```json
{
  "updated_at": "ISO", "updated_vn": "dd/mm/yyyy hh:mm",
  "chi_nhanh": ["PY"],
  "giai_doan": 1,
  "nhan_dinh": "1–2 câu kết luận",
  "tom_tat": [{"nhan": "...", "so": 5, "ghi_chu": "...", "canh_bao": false}],
  "muc": [{
    "id": "donhang", "ten": "nhãn nút", "tieu_de": "...", "mo_ta": "...", "ghi_chu": "...",
    "cot": ["Chi nhánh", "..."], "dong": [["PY", "..."]],
    "cot_cn": 0, "cot_so": [5], "cot_lech": 6
  }]
}
```

- `cot_cn`: chỉ số cột chi nhánh (`NT`/`PY`/`DL`) cho nút lọc; chi nhánh không có trong `chi_nhanh` thì nút mờ.
- `cot_so`: cột số (căn phải, định dạng vi-VN). `cot_lech`: cột có giá trị thì tô dòng là lệch.
- Cột STT do trang tự thêm.

## Lưu ý

- Repo công khai: `dms_bh.json` tải được bằng đường dẫn trực tiếp như `data.json`. Không ghi tài khoản, mật khẩu DMS.
