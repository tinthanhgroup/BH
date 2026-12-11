# Module Chấm công

`TinThanh_ChamCong_Sync.gs` → `chamcong.json` → `chamcong.html`

⚠️ **Khác với NhanSu_Sync/MKT_Sync**: file này **KHÔNG tự chứa CONFIG riêng** — bắt buộc phải dán vào **cùng Apps Script project** với `TinThanh_AutoSync.gs` để dùng chung biến `CONFIG.GITHUB_TOKEN/OWNER/REPO/BRANCH` (không tách project được như 2 file kia).

**Nguồn dữ liệu:** 1 folder Drive gốc (`DRIVE_FOLDER_ID`), bên trong là các **folder con = tên chi nhánh** (VD "Nha Trang", "Phú Yên"...). Admin mỗi chi nhánh tự thả file `.xlsx` chấm công vào đúng folder mình mỗi ngày, không cần đặt tên cố định — script luôn lấy file `.xlsx` **sửa gần nhất** trong mỗi folder. Thêm chi nhánh mới chỉ cần tạo thêm 1 folder con, không cần sửa code.

**Ghi đè theo từng chi nhánh riêng biệt** (không ghi đè toàn bộ `chamcong.json` mỗi lần chạy): nếu 1 chi nhánh không có file mới trong lần chạy này, dữ liệu cũ của chi nhánh đó trong `chamcong.json` vẫn được giữ nguyên — chỉ các chi nhánh vừa đọc được file mới mới bị thay thế.

**Mỗi bản ghi (1 người × 1 ngày) có các field chính:** `manv, ten, phong, chinhanh, ngay (ISO), thu, punches[] (danh sách giờ quẹt, đã sort), sopunch, giovao, giora, sogiolam, cocong (bool), thieucham (bool, true nếu chỉ quẹt đúng 1 lần), giovao_sang, giora_trua, giovao_chieu, giora_cuoi, co_chieu` — cộng thêm field nối từ Nhân sự: `phong_hr, to_hr, khoi_hr, capbac_hr, chucvu_hr, ten_hr, daNghiViec, manv_goc`.

**Join với Nhân sự — CÓ 2 LỚP xử lý trùng Mã NV, đừng nhầm là dư thừa nhau:**
1. **Lớp server (`.gs`, hàm `joinWithNhanSu_()`):** fetch thẳng `nhansu.json` (`JOIN_NHANSU=true`), match theo `Mã NV + Chi nhánh` trước, rơi về `Tên + Chi nhánh` nếu thiếu mã. Mã NV phụ (cột "Mã NV phụ" khai báo tường minh trong Sheet Nhân sự, xem [module-nhansu.md](module-nhansu.md)) được trỏ về cùng 1 hồ sơ ở bước này — **đây là cách gộp chắc chắn, dựa trên khai báo tường minh của HR**. Nếu người đã nghỉ việc (có trong `turnover`) và ngày chấm công sau ngày nghỉ → **loại bỏ dòng đó** (không tính là vắng nhầm sau khi đã nghỉ).
2. **Lớp client (`chamcong.html`, hàm `mergeDuplicateManv_()`):** xử lý các trường hợp HR **chưa kịp khai báo** Mã NV phụ. Heuristic: gom theo cùng Tên+Chi nhánh, mã nào có số ngày công ≤ `max(2, 15% số ngày công của mã nhiều nhất)` bị coi là "mã bóng ma" (vân tay phụ ít dùng) và tự gộp vào mã chính. Nếu ≥2 mã đều có nhiều ngày công gần nhau → **không tự gộp**, đẩy vào bảng "🔁 Cần kiểm tra thủ công" để người dùng tự xác nhận (rất có thể là 2 người trùng tên thật, không phải cùng 1 người).

**Giờ vào buổi chiều theo ngày (28/09/2026):** từ T2 28/09/2026 (tuần 40) là **13:15** (`GIO_VAO_CHIEU_MOI`, hàm `gioVaoChieu()`); ô cấu hình "Giờ vào buổi chiều" (mặc định 13:30) chỉ áp dụng cho các ngày trước mốc. **Giờ ra** cùng mốc là **17:00, thứ Bảy 15:45** (`GIO_RA_MOI`, hàm `gioRaChieu()`, HCNS NT xác nhận 11/12/2026; trước đó so với 17:15 nên "về sớm" NT T12 bị đếm 230 thay vì 67); ô "Giờ ra buổi chiều" (17:15) chỉ cho ngày trước mốc. Bảo vệ, tạp vụ có giờ riêng (`G:\My Drive\1. Project A\38. Cham cong\README.md`) – chưa áp dụng trên trang. `baocaotuan.html` (khối Nhân sự) dùng cùng quy tắc (`ccVaoChieu()`) — đổi 1 nơi nhớ đổi nơi kia.

**Ngày (`ngay`):** từ 11/12/2026 `.gs` lấy ngày từ giá trị ô (Date) → `yyyy-mm-dd`; trước đó đọc chữ hiển thị nên file kiểu Mỹ ("12/1/2026") bị ghi năm-ngày-tháng. Trang vẫn chạy `chuanHoaNgay_()` lúc tải: tự nhận định dạng **theo từng chi nhánh** rồi đổi về ISO (đã bỏ cờ chung `NGAY_YDM`). `baocaotuan.html` còn cờ `CC_YDM` chung — đúng khi `.gs` đã ghi ISO.

**Giữ 2 tháng (11/12/2026):** chi nhánh có file mới chỉ thay các tháng có trong file mới; `giuHaiThang_()` giữ tháng mới nhất + tháng liền trước theo lịch, bỏ phần cũ hơn.

Bố cục (anh Khanh chốt 11/12/2026, thay bố cục 28/10/2026): thanh ngữ cảnh (chọn chi nhánh, nút ‹ › chuyển tháng theo lịch, khoảng dữ liệu) → **1 Bảng công tháng** (`renderBangCong()`): dòng = người, nhóm theo phòng ban; cột = ngày 1–31 (Chủ nhật tô xám, ngày chưa tới gạch chéo); ký hiệu ưu tiên V vắng > ½ nửa ngày (lần cuối < 12:30 hoặc lần đầu ≥ 12:30) > 1 chấm 1 lần > T trễ > S về sớm > X; TVBH/Trưởng nhóm BH chấm 1 lần là đủ (`CHUC_VU_CHAM_1_LAN`); ngày của lần đồng bộ gần nhất (trước 17:30) chỉ xét V/T (`ngayChuaXong()`); cột tổng Công (½ = 0,5), Trễ (lượt), Sớm, 1 lần, Vắng; bấm ô hiện giờ chấm; ô tìm tên → khối **Trong ngày** (chọn ngày trong tháng đang xem): 2 so sánh chi nhánh (lũy kế theo tháng đang xem) → 3 đi trễ | 4 nghỉ/vắng → nhóm "Kiểm tra dữ liệu & thiết lập giờ chuẩn" (như cũ). Đã bỏ: xu hướng 10 ngày, bảng theo phòng ban, bảng nhân viên đi trễ (Chart.js không còn dùng).

**3 bảng chẩn đoán cuối `chamcong.html`** (đều dropdown, mặc định đóng khi không có gì bất thường):
- **"⚠ Nhân sự chưa khớp với dữ liệu Nhân sự"** — có chấm công nhưng không khớp được cả Mã NV lẫn Tên với sheet Nhân sự.
- **"🔁 Cần kiểm tra thủ công"** — nghi trùng vân tay nhưng lớp client không tự tin gộp (xem heuristic ở trên).
- **"👤 Nhân sự đang làm nhưng chưa có dữ liệu chấm công"** — có trong Nhân sự (đang làm) nhưng không thấy trong `chamcong.json`. Từ 09/2026 có thêm cột **Ghi chú**: nếu khớp `KHONG_CAN_CHAMCONG` hoặc `NHANVIEN_KHONG_CAN_CHAMCONG` (2 hằng số khai báo đầu `<script>` trong `chamcong.html`) thì ghi rõ lý do và dòng hiển thị mờ đi — người này **vẫn nằm trong danh sách** (không bị ẩn/loại), chỉ khác là không tính vào số đếm cảnh báo trên tiêu đề panel (biến `canChuY`). Đây là quyết định của quản lý (nhóm này không bắt buộc chấm công máy), không phải lỗi thiếu dữ liệu.
  - **Địa điểm làm việc = "Phan Rang"** luôn được ưu tiên xét đầu tiên trong `ghiChuKhongCanChamCong()`: mặc định không bắt buộc chấm công, không cần xét thêm chức vụ/phòng/tổ gì khác (dù trên sổ sách vẫn thuộc chi nhánh Nha Trang).
  - `KHONG_CAN_CHAMCONG`: theo Chi nhánh, xét **Chức vụ** và **Phòng** (Phòng dùng riêng cho khối Ban Giám đốc vì chức danh trong đó không cố định). Hiện tại: Nha Trang (chức vụ TVBH/Giám đốc bán hàng/Giám đốc dịch vụ; phòng "Ban Giám đốc NT"), Phú Yên (chức vụ Kế toán trưởng/Giám đốc bán hàng/Giám đốc dịch vụ; phòng "Ban Giám đốc PY").
  - `NHANVIEN_KHONG_CAN_CHAMCONG`: danh sách tên cá nhân được ưu tiên riêng, không theo chức vụ/phòng/tổ (hiện tại: Phạm Ngọc Phan Huy, Lê Văn Thanh).
  - Muốn đổi danh sách thì sửa thẳng 2 object này.
