# Module Radar chỉ số Dịch vụ (tab 3.2)

Thêm 18/12/2026 theo yêu cầu anh Khanh. Trang `chiso_dv.html`, nhúng iframe ở sub-tab **3.2. Radar chỉ số** của tab 3 "BC Dịch vụ" (chung quyền `dv`; 3.1 Tổng hợp là trang GTGT cũ). Người xem: quản lý Dịch vụ (anh Khanh chốt 18/12/2026: giữ DT/CVDV và tô đậm ô cao nhất).

## Nội dung

- Biểu đồ radar 5 chỉ số hiệu quả, 4 chi nhánh NT, PY, ĐL, BL (nút bật/tắt, chọn tháng; mặc định tháng gần nhất đã đủ ngày) + bảng số liệu gốc (có STT, cách tính từng chỉ số) + bảng Tham khảo.
- 5 trục: % đạt chỉ tiêu DT, DT bình quân/lượt, tỷ lệ doanh thu GTGT, DT bình quân/CVDV, lượt xe/CVDV/ngày. Bỏ hẳn tăng trưởng doanh thu và tỷ trọng bảo dưỡng (khỏi radar 18/12, khỏi bảng Tham khảo 19/12/2026, anh Khanh chốt sau phản biện lần 2: tăng trưởng trùng mức doanh thu với % đạt, kỳ gốc 11–12/2025 bất thường làm trục trống; bảo dưỡng là cơ cấu, ngược chiều DT/lượt); bỏ tỷ lệ xe quay lại (anh Khanh chốt 18/12/2026 sau phản biện lần 2: đo tỷ trọng khách cũ chứ không đo giữ khách, 4 chi nhánh luôn 72–86% nên gần như không phân biệt; thay bằng khách loại A của Nhắc bảo dưỡng thì khó cập nhật hằng tháng). Tham khảo (không vẽ): lượt xe/ngày, doanh thu (quy mô), doanh thu xe ngập, tỷ trọng SCC, đồng sơn (cơ cấu, không phải tốt/xấu), tăng trưởng lượt xe, số lệnh, số CVDV.
- Định nghĩa từng chỉ số: mảng `CHI_SO`, `THAM_KHAO` đầu `Chi so DV/chiso_dv.py` (cũng in trên trang).
- **Radar xưởng (KQKD) đặt cạnh radar vận hành** (anh Khanh chốt 19/12/2026, cách 1): khung phải của trang hiện radar 8 chỉ số xưởng cùng tháng đang chọn, đọc `kqkd.enc.json` và giải mã bằng mật khẩu KQKD ngay trên trang (chung khóa nhớ `kqkd_mk` với tab 8, đã mở ở tab 8 thì tự mở). Nhóm Dịch vụ không có mật khẩu chỉ thấy ô khóa. Tháng chưa chốt sổ KQKD thì báo các tháng đã có. Danh sách trục `XCS` trong `chiso_dv.html` phải khớp `RD_CS` của `9. KQKD\scripts\dash_kqkd_index.html`; định nghĩa: `9. KQKD\PHAN_TICH.md` mục "Tab con 7".

## Quy tắc đã chốt (anh Khanh, 18/12/2026; sau phản biện)

- **Điểm:** mỗi chỉ số lấy chi nhánh tốt nhất của chính chỉ số đó (trong các chi nhánh đang chọn) = 100, chi nhánh khác theo tỷ lệ; % đạt chỉ tiêu chặn ở 100% trước khi quy điểm; chọn dưới 2 chi nhánh thì trang nhắc.
- **Bỏ xe ngập** khỏi mọi chỉ số: lệnh trong danh sách xe ngập (Dropbox `2. DV/Data/12. Xe ngap nuoc`, như `so_sanh_cn.py` của KQKD). Doanh thu như Apps Script Dịch vụ: bỏ bảo hành, xe Cty Tín Thanh, lệnh ngoài Master Data.
- **Chỉ tiêu không gồm doanh thu xe ngập** (anh Khanh xác nhận 18/12/2026, chỉ tiêu 6 tháng cuối 2026): % đạt chỉ tiêu so doanh thu đã bỏ xe ngập là đúng cơ sở.
- **Chỉ tiêu ĐL, BL:** chỉ tiêu chỉ giao chung Lâm Đồng → chia theo tỷ trọng doanh thu thường xuyên 12 tháng trước (ước tính, dấu * trên bảng).
- **Doanh thu GTGT:** chuẩn trang Tra cứu GTGT (project 19): tiền công các mã GTGT trong `Quy uoc DV GTGT v3.xlsx`, chưa VAT, bỏ nội bộ (LOCAL), bảo hành; chưa gồm phụ gia (vật tư). Đối chiếu T12/2026 khớp `dv_bc.json` project 19.
- **CVDV:** người trong sheet CVDV mở từ 20 lệnh trong tháng (loại tài khoản giám đốc, dùng chung).
- **Tăng trưởng lượt xe** (Tham khảo): không tính khi kỳ gốc bất thường: 11–12/2025 (lũ, thiếu dữ liệu DMS) hoặc thấp hơn 70% trung vị tháng năm trước.
- **Cảnh báo tháng:** tháng có lệnh chương trình HCD ≥ 5% số lệnh (vd. 12/2026: 370 lệnh) thì hiện cảnh báo.

## Dữ liệu và cập nhật

- `chiso_dv.json` (chỉ số tổng hợp theo tháng × chi nhánh, không có biển số, tên khách, số RO) do `Chi so DV/chiso_dv.py` sinh từ `G:\My Drive\1. Project A\13. DV - Master Data` (Master Data PBI + CVDV, Doanh thu, QR-Chi tiet Ro) và `chitieu_dv.json`. Chạy tay trên máy chính (~1 phút), rồi commit + push:
  `python -X utf8 "C:\Data\BH\Chi so DV\chiso_dv.py" --kqkd`
- `--kqkd`: ghi thêm `radar_dv.json` vào các thư mục `9. KQKD\3. Nhan xet\Trang KQKD T<MM>-YYYY` cho radar xưởng của tab 8 KQKD (mã hóa; xem `docs/module-kqkd.md`).
