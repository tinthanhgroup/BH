# CLAUDE.md

Repo này là project con của **Project A** (`G:\My Drive\1. Project A`), đặt ở `C:\Data\BH` để git không bị Google Drive đồng bộ. **Đầu mỗi phiên, đọc `G:\My Drive\1. Project A\CLAUDE.md`** (lãnh đạo, quy định nội bộ, ranh giới nội dung các file, cập nhật STATUS, trang tiến độ) và làm theo như thể repo này vẫn nằm trong Project A.

Chỉ ghi những gì đang áp dụng. Chi tiết kỹ thuật ở `docs/` (bảng dưới); tiến độ ở `STATUS.md`; nhật ký cũ ở `NHAT_KY.md`.

## Tổng quan

Hệ thống báo cáo nội bộ **Hyundai Tín Thanh** (chi nhánh Nha Trang/Đà Lạt/Phú Yên/Phan Rang/Bảo Lộc): **file HTML tĩnh trên GitHub Pages** (`tinthanhgroup/BH`, nhánh `main`) tự `fetch()` các file `.json` trong repo; `.json` do **Google Apps Script** (`.gs`, chạy trên Google Sheet nội bộ) đồng bộ và push lên GitHub theo trigger.

- **Không có backend, không build step:** mỗi `.html` là single-file, JS/CSS inline. Sửa xong là dùng được.
- **Code, comment, tên biến tiếng Việt có dấu** (kể cả string, key object) — chủ ý, giữ nguyên convention.
- `.gs` **không deploy qua git**: bản sao local ở `apps-script/` (gitignored, có token thật) chỉ có hiệu lực khi người dùng dán vào script.google.com.

## Bản đồ tài liệu

| Việc đang làm | Đọc |
|---|---|
| Sửa một trang/tab module | `docs/module-<tên>.md` của module đó: hanghoa (tab 1 Hàng hóa, KCK, Creta), chamcong, nhansu, nhacungcap, mkt, fbads, kmdoithu, chinhsach, quydinh, crm, baocaotuan, loinhuan, kqkd, chisodv (tab 3.2), chisobh (tab 2.4), thiphan (tab 2.6), dmsbh (nút Đối chiếu DMS ở tab 1) |
| Tab/sub-tab, lazy-load, style dùng chung giữa các trang, phân quyền | `docs/giao-dien-va-phan-quyen.md` |
| Sửa / thêm script `.gs`, trigger | `docs/apps-script.md` |
| Cập nhật tay: chỉ tiêu, KCK dự phòng, chính sách HTV, quy định nội bộ, nhà cung cấp | `docs/cap-nhat-thu-cong.md` |
| Cloudflare Worker (địa chỉ mới, đăng nhập thật, file công khai/lọc), deploy | `docs/cloudflare.md` |
| Đặt hàng xe với HTV (quy tắc, đề xuất chi nhánh, công văn) | project Drive `G:\My Drive\1. Project A\36. Dat hang` (README = quy tắc) |

Chỉ mở file `docs/` của phần đang sửa, không đọc hết.

## Trang HTML (root repo)

`index.html` (desktop, các tab + Admin), `mobile.html` (rút gọn, không có HCNS/MKT), và các trang module nhúng iframe, lazy-load khi mở: `chamcong`, `nhansu` (sub-tab của tab 4 HCNS), `fbads`, `mkt`, `km_doi_thu` (sub-tab của tab 5 MKT), `theo_doi_chinh_sach`, `quy_dinh_noi_bo`, `nhacungcap` (sub-tab 6.1–6.3 của tab 6 Tra cứu văn bản, mở tự do), `crm` (sub-tab 2.2 của tab 2 Bán hàng, tab 7 riêng đến 18/12/2026), `baocaotuan` (tab 7), `kqkd` (tab 8, số liệu mã hóa; tab 8–9 đổi thành 7–8 ngày 18/12/2026); tab 3: 3.1 nhúng trang tra cứu GTGT (Tổng hợp), 3.2 `chiso_dv` (radar chỉ số Dịch vụ), 3.3 Tiếp nhận và 3.4 Công việc cần làm sớm (trang tra cứu `?nhung=tonghop&muc=lt|ls`, mọi chi nhánh, chốt 18/12/2026), 3.5 Power BI cũ (Admin + nhóm Dịch vụ; tab 10 riêng đến 18/12/2026). Bảng đầy đủ: `docs/giao-dien-va-phan-quyen.md`.

- `index.html` và `mobile.html` **trùng dữ liệu có chủ đích** (`KCK_DATA`, `KCK_DATE`): sửa một file thì kiểm tra file kia.
- Trang module **không có `<h1>`**. Chuẩn giao diện từ 27/10/2026: phong cách tab Hàng hóa / Bán hàng, dùng file chung `chung.css`; từ 21/11/2026 trang tab 4–8 nạp thêm `giao-dien-1.css` ("Giao diện 1 – tinh tế", chỉ dùng trên máy tính). Chi tiết: `docs/giao-dien-va-phan-quyen.md`.
- Phân quyền là khoá **client-side** (ẩn hiển thị), không phải bảo mật thật; không tự nâng cấp. Mục "Xe chưa xuất HĐ" dùng cờ `_isAdmin`/`_isGD` riêng, giữ tách biệt với quyền tab Nhân sự.

## Bẫy bắt buộc nhớ khi sửa `.gs`

1. `TinThanh_Auth.gs` (và `TinThanh_DichVu_Sync.gs` phần `doGet`) là **Web App**: sửa xong phải Deploy → Manage deployments → **New version**; chỉ Save thì URL đang chạy không đổi.
2. Giới hạn **~20 trigger/project**: luôn dùng 1 trigger lặp (`.everyHours(n)`), **không** dùng vòng lặp `.atHour(h).create()`. Thêm script/trigger mới → nhắc người dùng kiểm tra trang ⏰ Triggers trước.
3. File `.gs` gửi người dùng chỉ có **placeholder** (`"NHAP_GITHUB_TOKEN"`…), nhắc họ tự điền; không xóa/thay giá trị thật trong `apps-script/`.
4. Cài/xóa trigger: dùng cặp hàm có sẵn `setupXxxTrigger()` / `removeXxxTrigger()`.
5. FBAds, Báo cáo tuần, Dịch vụ: **GET JSON cũ → gộp → PUT** (Sheet không giữ lịch sử); các script khác ghi đè thẳng.

## Khái niệm nghiệp vụ hay nhầm

- **"Xuất hồ sơ" = "Xuất hóa đơn" = "Xuất HĐ"** — cùng một field (`xuatHoSo`).
- **"Bán ngang"** = bán xe cho đại lý khác — cột "Nguồn khách" = `"Khác"`.
- **Xe ngập nước** (ô "KH đặt cọc" chứa "ngập nước") bị loại khỏi **mọi** báo cáo (`_initFromRecords()`). Ngoại lệ: xe ngập nước **có Ngày báo bán** = bán nội bộ làm xe công vụ → chỉ cộng vào bảng 9/10/11 "Thực hiện chỉ tiêu" (`window._banNoiBo`); không tính tốc độ bán, SL hợp đồng, doanh số bán lẻ, tồn kho.
- **Palisade 2 phiên bản bán song song:** đời cũ (tính chỉ tiêu) và **LX3** = All New Palisade Hybrid (phiên bản có "Hybrid") — HTV không tính vào chỉ tiêu bán hàng, đặt hàng → bỏ khỏi bảng 9/10/11, theo dõi riêng ở bảng 12. Không nhận diện LX3 theo năm SX (đời cũ cũng có xe SX 2026). Chi tiết: `docs/module-hanghoa.md`.
- **Creta CKD/CBU:** màu chứa "CKD" = lắp ráp trong nước, không có = nhập khẩu (CBU). Tính toán **không tách** CKD/CBU; đuôi " CKD" chỉ hiện ở bảng Hàng hóa (trường `pbHH`) cho khách, TVBH biết (chốt 25/12/2026). Đã bỏ chữ "FACELIFT".
- **Kho hàng hóa** (NT/ĐL/PY/PR/BL — 5 chi nhánh) ≠ **Kho MKT Fanpage** (NT/PY/ĐL — 3 chi nhánh).
- **KCK** = "Kho hàng sẵn Nhà máy" (Hyundai Thành Công — **HTV**). Cờ "sắp hết" (`r:1`) theo **màu chữ ĐỎ ở ô "Năm SX"** trong file HTV, không theo giá trị năm. Code cũ của nút Admin `uploadKCK()` suy theo năm là sai, chưa dọn.
- **Chỉ tiêu tháng** chỉ lấy từ `TARGETS_BY_YEAR[năm]` trong `index.html`, bảng 11A năm nay, 11B năm trước (31/12/2026; từ 18/12/2026 bỏ chỉ tiêu lưu `localStorage` và xóa bản lưu cũ trên máy người xem). Đổi chỉ tiêu = sửa mảng của năm đó.

## Trước khi sửa bất kỳ file nào

1. Sau khi sửa `<script>` inline: máy **không có `node`** → kiểm tra bằng Edge headless (`msedge.exe --headless=new --disable-gpu --no-sandbox --virtual-time-budget=5000 --enable-logging=stderr --dump-dom <file URL>`): `stderr` không có `SyntaxError`/`Uncaught`, DOM có đúng nội dung mong đợi.
2. Có thể `git add`/`git commit` khi người dùng yêu cầu (GitHub Pages tự deploy sau push). **Luôn hỏi xác nhận trước khi `git push`**, kể cả khi đã push trong cùng phiên.

## Cập nhật trạng thái

`STATUS.md` là nơi duy nhất ghi tiến độ. Khung và cách cập nhật (gồm chạy `G:\My Drive\1. Project A\dashboard\build.py` rồi đăng lại trang tiến độ): mục "Cập nhật trạng thái" trong `G:\My Drive\1. Project A\CLAUDE.md`. Không sửa tay bảng trong `TONG_HOP.md`.
