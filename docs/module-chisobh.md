# Module Radar chỉ số Bán hàng (tab 2.4)

Thêm 23/12/2026 theo yêu cầu anh Khanh, cùng cách làm với radar Dịch vụ (`docs/module-chisodv.md`). Trang `chiso_bh.html`, nhúng iframe ở sub-tab **2.4. Radar chỉ số** của tab 2 "BC Bán hàng" (quyền `bhrd` = ai có quyền `bh`; thanh sub-tab tab 2 hiện cho cả người không có quyền CRM, nút 2.2 CRM ẩn với họ).

## Nội dung (anh Khanh chốt 23/12/2026)

- 3 chi nhánh theo chỉ tiêu HTV: NT (gồm PR), ĐL (gồm BL, ĐN), PY; theo nguồn khách. Bỏ xe ngập nước, xe bán ngang.
- Kỳ **lũy kế 3 tháng** (PY chỉ 9–15 xe/tháng, từng tháng nhiễu); ô chọn tháng cuối kỳ, mặc định kỳ kết thúc ở tháng đã đủ.
- 5 trục:
  1. % đạt chỉ tiêu: xe báo bán DMS ÷ chỉ tiêu 3 tháng, **lấy từ trang chính** (`window.getRadarBH()` trong `index.html` trả `bbMap` và `targetsNam` = `TARGETS_BY_YEAR`, chỉ tiêu theo năm của từng tháng) để khớp bảng 9–11 (chuyển chỉ tiêu, xe ngập bán nội bộ, bỏ Palisade LX3). Chặn 100% khi quy điểm. Mở trang riêng (không qua tab 2) thì trục này trống.
  2. Lợi nhuận gộp bình quân/xe: `loinhuan.json` khóa `bb` (theo xe báo bán), bỏ xe nội bộ; công thức như `docs/module-loinhuan.md`. **Chỉ vẽ khi có quyền `ln`** (trang chính truyền `?ln=1`; MKT không thấy) — khóa client-side như ô KPI Lợi nhuận.
  3. Chi phí KM/giá bán ↓: tổng chi phí KM ÷ tổng giá bán, từ `loinhuan.json` (có định mức tạm tính).
  4. Số ngày tồn kho bình quân ↓: ngày nhập kho → ngày báo bán, xe báo bán trong kỳ (`data.json`).
  5. Xe ký/TVBH/tháng: xe ký (ngày đặt cọc) ÷ số TVBH có ký trong kỳ ÷ 3; đọc như mức tải.
- Điểm: chi nhánh tốt nhất trong các chi nhánh đang chọn = 100; ↓ thấp là tốt (thấp nhất = 100). Bảng Tham khảo: xe báo bán, chỉ tiêu 3 tháng, xe ký, số TVBH.
- Không đưa vào: doanh số phụ kiện (gần như chưa nhập), tỷ lệ vay, xuất bảo hiểm, tỷ lệ xuất hóa đơn (anh Khanh không chọn).

## Dữ liệu

Không có script riêng: trang đọc thẳng `data.json` (Apps Script tự cập nhật) và `loinhuan.json` (6h hằng ngày), nên tự có số mới.
