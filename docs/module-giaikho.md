# Trang Giải kho (`giaikho.html`)

Thêm 20/12/2026 (anh Khanh chốt: quét hằng tuần, xem trên dashboard; chỉ Admin và BGĐ; chấp nhận số liệu công khai trong repo).

- **Mở từ:** sub-tab **2.3 Giải kho** của tab 2 BC Bán hàng (`#tab-gk`, link `#gk`, từ 21/12/2026; trước đó là cửa sổ nổi từ ô "Giải kho" tab 1 Hàng hóa). Quyền `gk` thêm vào `_allowedTabs` trong `_applyAuthSession()` khi `_isAdmin||_isGD`; nút 2.3 (`.gk-sub`) chỉ hiện khi có quyền đó. Lazy-load iframe `https://tinthanhgroup.github.io/BH/giaikho.html` trong `_doSwitchTab()`. Khoá client-side như mọi mục khác.
- **Bố cục (21/12/2026): một màn hình** (màn ≥ 1000×560 px; hẹp hơn thì cuộn trang). KPI → 1 Phân nhóm (bấm dòng nhóm để lọc) → 2 Danh sách xe (cuộn trong khung, lọc kho; ghi chú xe hiện ở biểu tượng ⓘ) | cột phải 3 Việc tuần này: nút mở bản nháp (hộp nổi), cảnh báo, xe đã bán, ghi chú dữ liệu (thu gọn).
- **Dữ liệu:** `giaikho.json` — sinh ở Project A bởi `25. Giai kho/scripts/giai_kho_tuan.py` (tác vụ máy phụ `ProjectA - Giai kho tuan`, 7h thứ Hai), đẩy thẳng qua GitHub API. **Không sửa tay**; cách tính, nhóm, mức: `G:\My Drive\1. Project A\25. Giai kho\README.md`.
- **Trường chính:** `tong` (số xe, vốn, lãi/tháng, theo nhóm), `so_sanh` (so tuần trước: xe đã bán, xe mới vào nhóm 1–2), `canh_bao` (sắp chạm mốc, điều chuyển, thiếu dữ liệu), `ban_nhap` (bản nháp chương trình, chưa duyệt), `nhom` (tham số nhóm), `xe[]` (từng xe; `ct_duyet` khi phiên bản có chương trình đã duyệt), `ghi_chu`.
- **Giao diện:** `chung.css` (họ tab 1–3, không nạp `giao-dien-1.css`); mọi bảng có cột STT; chỉ dùng trên máy tính.
