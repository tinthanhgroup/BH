# Module Thị phần theo phân khúc (tab 2.5)

Thêm 31/12/2026 theo yêu cầu anh Khanh: để GĐBH xem tại vùng của mình thị phần Hyundai từng phân khúc thế nào. Trang `thi_phan.html`, nhúng iframe ở sub-tab **2.5. Thị phần** (2.6 trước 31/12/2026) của tab 2 (key `tp`, link `#tp`; quyền `tp` = ai có quyền `bh`, mọi GĐBH xem được cả 4 vùng).

## Nội dung (anh Khanh chốt 31/12/2026)

- **Vùng:** Khánh Hòa, Ninh Thuận, Phú Yên, Lâm Đồng (tỉnh cũ), hoặc cả vùng Tín Thanh. Theo nơi khách đăng ký xe, không theo đại lý bán.
- **Kỳ:** mặc định 3 tháng gần nhất (từng tháng số quá nhỏ); có từng tháng và lũy kế. "Kỳ trước" = số tháng bằng nhau liền trước, không chồng nhau.
- **Loại biển:** tất cả, biển trắng (gồm mọi loại không phải biển vàng), biển vàng. Thị phần toàn quốc lọc theo cùng loại biển.
- **Thừa/thiếu (xe)** = xe Hyundai − xe phân khúc tại vùng × thị phần toàn quốc của phân khúc. Dòng tổng cộng các phân khúc. Tô màu khi chênh từ 3 xe (`MUC_TO`).
- Phân khúc dưới 30 xe trong kỳ (`IT_XE`): thị phần in nhạt, không đưa vào câu nhận định.
- Phân khúc Hyundai không có xe (Mini Car, B, D, Khác) để riêng cuối bảng, không vẽ biểu đồ. Danh sách tự suy từ dữ liệu toàn quốc.
- Bấm phân khúc → mục 2: 8 mẫu xe bán nhiều nhất và thị phần theo tháng so với toàn quốc.

## Dữ liệu

`thi_phan.json`, **cập nhật tay mỗi tháng** khi có số đăng kiểm mới: `G:\My Drive\1. Project A\7. Dang kiem\Script\xuat_bh.py` (bước 9 trong `HUONG_DAN.md` cùng thư mục), rồi commit, push. Sau ngày 15 mà chưa có số tháng trước thì trang hiện nhãn "chưa cập nhật".

**Repo công khai:** file chỉ có số cộng theo tháng, tỉnh, phân khúc, mẫu xe, loại biển (anh Khanh đồng ý công khai 31/12/2026). Không đưa VIN, biển số, địa chỉ, tên nguồn cung cấp. Toàn quốc chỉ ghi tổng phân khúc và mẫu xe Hyundai.
