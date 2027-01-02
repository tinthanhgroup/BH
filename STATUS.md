# Status – Hệ thống báo cáo nội bộ Hyundai Tín Thanh (BH)
Cập nhật: 02/01/2027

## Trạng thái: 🟡 Cần chú ý

- **Việc gấp nhất:** Công nợ BH Phú Yên: dán `TinThanh_CongNo_Sync.gs` (báo cáo tuần)
- **Đang chờ:** Loan (KTT): gửi quy định cũ về lãi nội bộ / xe bán ngang (nếu có) để rà soát trùng lặp với QĐ 03.26

Hệ thống đang chạy, auto-sync bình thường. Kế hoạch đặt hàng xe (đề xuất chi nhánh, công văn HTV, quy tắc đặt hàng) chuyển sang project `G:\My Drive\1. Project A\36. Dat hang` từ 09/12/2026; BH chỉ giữ bảng web "Giả định đặt hàng". Mô tả hệ thống: xem `CLAUDE.md` và `docs/`.

## Việc tiếp theo
- [ ] Chuyển BH sang repo riêng tư + Cloudflare Worker (đọc repo bằng token): chờ anh Khanh chốt 3 repo công khai còn lại (tra-cuu-kh, bao-cao, Hang-hoa) làm cùng đợt hay sau, và giao Thắng (IT) chuyển DNS `hyundainhatrang.vn` sang Cloudflare để gắn `bh.hyundainhatrang.vn` (chạy thử trước trên workers.dev). Đã chốt 02/01/2027: đăng nhập bằng **mật khẩu nhóm hiện có** (Worker kiểm tra qua Tin Thanh Auth, cấp phiên; không dùng Cloudflare Access email); `mobile.html` để công khai, đọc file hàng hóa riêng không có giá vốn, giá bán, lợi nhuận, công nợ; giữ tên khách đặt cọc và TVBH; link cũ github.io chuyển hướng sang địa chỉ mới
- [ ] Admin kiểm tra giá bán DS NỢ XE: Palisade Calligraphy 7 chỗ PY (khung …001624) ghi 1.489 tr, thấp hơn mức 1.699 → lỗ ≈ 141 tr; 4 khách DS nợ chưa có giá bán
- [ ] Công nợ BH Phú Yên (báo cáo tuần): dán `TinThanh_CongNo_Sync.gs` vào script.google.com (điền token, bật Drive API, chạy ▶ `congNoSyncNgay` rồi `setupCongNoTrigger`), kế toán trưởng cập nhật file mỗi thứ 7 (kể cả đổi ngày "ĐẾN" ở ô A1); push `baocaotuan.html` + `congno.json`
- [ ] Báo cáo tuần: dán hàm `doanhThuDVTuDong()` vào script Báo cáo tuần, chạy 1 lần (xoá + bỏ tô cam ô C15, sửa mục J Hướng dẫn ở NT, PY, file mẫu)
- [ ] Quy ước tên chiến dịch FB: chốt ý nghĩa VM (Vùng miền), CDR ghi theo quý, ngày áp dụng; phổ biến MKT chi nhánh; sau đó sửa `phanLoaiChienDich()` đọc theo mẫu
- [ ] Nhận quy định cũ từ Loan (nếu có): rà soát trùng lặp với cách tính lãi nội bộ hằng tuần của PKT; cần thì đề xuất chị Đào sửa đổi QĐ 03.26
- [ ] KCK: dán `TinThanh_KCK_Sync.gs` (bản 02/11, thêm chặn ghi đè lùi) vào script.google.com trước lần đồng bộ kế tiếp, nếu không `kck.json` bị kéo về bản HTV 20/10
- [ ] Sửa hàm `uploadKCK()` (nút Admin): đang nhận diện "xe sắp hết" theo năm SX, đúng ra phải theo chữ đỏ ở ô "Năm SX"
- [ ] Báo cáo tuần: xoá 2 bản sao lưu "… sao luu truoc tach VP …" (NT, PY) trên Drive khi chạy ổn vài ngày
- [ ] Báo cáo tuần – quyền file: chuyển chủ sở hữu NT, PY (đang là khanhpt235) sang tinthanhgroup123 (làm tay, tinthanhgroup123 bấm chấp nhận); thêm khanhpt235 vào file ĐL; sau đó cấp quyền sửa theo email từng người (cần danh sách email NT, PY) rồi khoá link về chỉ xem
- [ ] Báo cáo tuần Đà Lạt: đã tạo file (`1-_MDVNi…`, 31/10) và thêm vào `SHEET_IDS`; còn dán script → ▶ `setupBaoCaoTuanTriggers` → ▶ `syncBaoCaoTuan`, chia sẻ file cho ĐL
- [ ] Kiểm tra admin chạy .bat có dòng "Da chep Master Data len Google Drive" và `dichvu.json` cập nhật ngày mới
- [ ] Kiểm tra log `apDungLichMoi`: câu chữ hạn chót trong Hướng dẫn / sheet 6 / sheet 7 đã đổi hết
- [ ] Trang Chính sách: xác nhận IONIQ 5 còn áp dụng (đang hiện Active); tìm bản có số của T2, IONIQ 5, Bổ sung T1; bổ sung CV 160/161 (thưởng quý 2) nếu cần

## Đang chờ
- Loan (KTT): góp ý 22/10 – PKT đang đối chiếu công nợ nội bộ và tính lãi nội bộ hằng tuần (cả xe bán ngang), cho rằng phần lãi sau điều chuyển của QĐ 03.26 bị trùng. Anh đã trả lời: đối chiếu định kỳ PKT tự sắp xếp; QĐ quy định chi phí thuộc chi nhánh nào trong 4 trường hợp; nhờ Loan gửi quy định trước đó (nếu có) để anh rà soát
- HTV giao chỉ tiêu bán hàng 2027 theo tháng → điền `TARGETS_BY_YEAR[2027]` trong `index.html` (bảng 9, 10, 11A đang trống chỉ tiêu)

## Mốc sắp tới
- Không có (mốc đặt hàng ở project `36. Dat hang`)

## Nhật ký
| Ngày | Sự kiện |
|---|---|
| 02/01/2027 | Hiệu lực bảo lãnh/LC (tab 1: Chi tiết tồn kho, bảng giá HTV) cập nhật theo CV 161/2026 (20/11/2026): Palisade LX3 15 ngày (trước ghi sai 30), nhóm 2 (Creta, Tucson, Stargazer, Santa Fe, Grand i10, Venue, Accent) 30 ngày, nhóm 3 (Elantra, Custin, LX2, IONIQ, bản Vin25) "Trưng bày" |
| 02/01/2027 | Dựng Worker `bh.tinthanhgroup.workers.dev` (đăng nhập mật khẩu nhóm, chưa đăng nhập chỉ nhận dữ liệu đã lọc cột tiền); `index.html` tự nhận địa chỉ Cloudflare, github.io chạy như cũ: docs/cloudflare.md |
| 02/01/2027 | Giảm commit: AutoSync, CRM ngưng 22h–6h, FB Ads ngưng 0h–6h (sửa online bằng clasp); kiểm tra lại sáng 03/01 |
| 01/01/2027 | Bảng 8 Vinh danh TVBH giữ cả năm 2026 đến hết 10/02/2027 (chờ tổng kết năm), 11/02 tự về "Từ đầu năm"; đã đẩy lên |
| 31/12/2026 | Bỏ 2.5 Họp với HTV (xóa `dathang_dp.html`), Thị phần thành 2.5; bảng 11 tách 11A (2027, chưa có chỉ tiêu) và 11B (2026); bảng 2 tối đa 15 tháng; đã đẩy lên |
| 31/12/2026 | Làm trang 2.6 Thị phần theo phân khúc cho GĐBH (`thi_phan.html`, `thi_phan.json` T5–T11), anh Khanh duyệt, đã đẩy lên: docs/module-thiphan.md |
| 28/12/2026 | 2.6 Đối chiếu DMS: dữ liệu `dms_bh.json` do project `43. DMS ban hang` ghi mỗi giờ 7h–18h (máy phụ); tiến độ theo dõi ở project 43 |
| 28/12/2026 | Khảo sát DMS bán hàng PY (chỉ xem): 7 báo cáo dùng được, đối chiếu thử khớp phần lớn; quy tắc chỉ xem, không ghi: docs/module-dmsbh.md |
| 28/12/2026 | Thêm 2.6 Đối chiếu DMS bán hàng (`dms_bh.html`, chỉ Admin, chưa có dữ liệu; làm trước với PY): docs/module-dmsbh.md |
| 26/12/2026 | Bảng 12 Palisade LX3 thêm cột LN gộp, tỷ lệ, dòng tổng (quyền ln; gồm bán ngang, khách chờ xe theo DS NỢ XE, giá vốn chưa có thì ước theo phiên bản): docs/module-hanghoa.md. Đã dán AutoSync 05/12 |
| 25/12/2026 | Các trang tải JSON từ GitHub Pages thay raw.githubusercontent (raw trả 503; tac_vu qua API GitHub). Creta: tính toán không tách CKD/CBU, CKD chỉ hiện ở Hàng hóa: docs/module-hanghoa.md. 2.5 thêm bảng A đề xuất đặt hàng 3 chi nhánh |
| 23/12/2026 | Tab 2 thêm sub-tab 2.4 Radar chỉ số bán hàng (5 trục, lũy kế 3 tháng; Lợi nhuận ẩn với MKT; `docs/module-chisobh.md`) |
| 20/12/2026 | Thêm trang Giải kho (`giaikho.html`, ô "Giải kho" tab Hàng hóa, chỉ Admin và BGĐ; dữ liệu `giaikho.json` máy phụ ghi 7h thứ Hai): docs/module-giaikho.md |
| 18/12/2026 | Chuẩn tab dashboard (6 điều, `Kien truc agent/giao-dien-2-dieu-hanh/QUY_CHUAN.md` mục 4). Đợt 1: tab 2 bảng 9–10 hết tràn dưới 1600px; 5.2 thêm ô "Tuần đạt quy định"; 5.1 tiền làm tròn triệu/nghìn đ |
| 19/12/2026 | Tab 3.2 đặt radar xưởng (KQKD, khóa mật khẩu KQKD) cạnh radar vận hành (`docs/module-chisodv.md` mục Nội dung) |
| 19/12/2026 | Radar 3.2: xóa hẳn tăng trưởng doanh thu, tỷ trọng bảo dưỡng khỏi bảng Tham khảo (`docs/module-chisodv.md` mục Nội dung) |
| 18/12/2026 | Radar 3.2 còn 5 trục: tăng trưởng DT, tỷ trọng bảo dưỡng chuyển xuống bảng Tham khảo (`docs/module-chisodv.md` mục Nội dung) |
| 18/12/2026 | Radar 3.2 và radar xưởng KQKD bỏ trục tỷ lệ xe quay lại (phản biện lần 2; `docs/module-chisodv.md` mục Nội dung) |
| 18/12/2026 | Đổi số tab: BC tuần 8 → 7, KQKD 9 → 8 (link `#bct`, `#kqkd` giữ nguyên; docs, agent giao diện, `9. KQKD` sửa theo) |
| 18/12/2026 | CRM gom vào tab 2 thành sub-tab 2.2 (quyền `crm` như cũ, KTT không thấy); thanh tab còn 8 tab + Admin |
| 18/12/2026 | Dọn dẹp sau phản biện: tab Admin thêm link `tac_vu.html`; Artifact "Quy tắc đặt hàng xe" đổi nguồn sang `36. Dat hang` (`artifact.json`); bảng file docs thêm `chiso_dv`, `palisade`, `tac_vu` |
