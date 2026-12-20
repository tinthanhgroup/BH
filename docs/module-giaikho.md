# Trang Giải kho (`giaikho.html`)

Thêm 20/12/2026 (anh Khanh chốt: quét hằng tuần, xem trên dashboard; chỉ Admin và BGĐ; chấp nhận số liệu công khai trong repo).

- **Mở từ:** ô "Giải kho" trong hàng ô thống kê tab 1 Hàng hóa (`mkStats()`), chỉ render khi `_isAdmin||_isGD`; bấm mở cửa sổ nổi `#gk-modal` (`_openGkModal()`/`_closeGkModal()`, Esc để đóng) nhúng `https://tinthanhgroup.github.io/BH/giaikho.html`. Khoá client-side như mọi mục khác.
- **Dữ liệu:** `giaikho.json` — sinh ở Project A bởi `25. Giai kho/scripts/giai_kho_tuan.py` (tác vụ máy phụ `ProjectA - Giai kho tuan`, 7h thứ Hai), đẩy thẳng qua GitHub API. **Không sửa tay**; cách tính, nhóm, mức: `G:\My Drive\1. Project A\25. Giai kho\README.md`.
- **Trường chính:** `tong` (số xe, vốn, lãi/tháng, theo nhóm), `so_sanh` (so tuần trước: xe đã bán, xe mới vào nhóm 1–2), `canh_bao` (sắp chạm mốc, điều chuyển, thiếu dữ liệu), `ban_nhap` (bản nháp chương trình, chưa duyệt), `nhom` (tham số nhóm), `xe[]` (từng xe; `ct_duyet` khi phiên bản có chương trình đã duyệt), `ghi_chu`.
- **Giao diện:** `chung.css` (họ tab 1–3, không nạp `giao-dien-1.css`); mọi bảng có cột STT; chỉ dùng trên máy tính.
