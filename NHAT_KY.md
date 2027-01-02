# Nhật ký lưu trữ – Hệ thống báo cáo nội bộ Hyundai Tín Thanh (BH)

Chuyển từ `STATUS.md` bằng `dashboard/luu_tru.py`. Chỉ thêm, không sửa nội dung cũ. Tình hình hiện tại: `STATUS.md`.

## Nhật ký

| Ngày | Sự kiện |
|---|---|
| 18/12/2026 | Tab 10 Power BI gom vào tab 3 thành 3.5 Power BI (cũ), quyền như cũ (Admin + nhóm Dịch vụ); thanh tab còn 9 tab |
| 18/12/2026 | Tab 3 thêm 3.3 Tiếp nhận, 3.4 Công việc cần làm sớm (nhúng trang tra cứu, mọi chi nhánh; chờ dán Code.gs tra cứu, xem STATUS project 19) |
| 18/12/2026 | Tab 6 đổi thành "Tra cứu văn bản" (mở tự do): 6.1 Chính sách HTV, 6.2 Quy định nội bộ, 6.3 Nhà cung cấp CSVC (chuyển từ tab 4); tab 4 HCNS khoá cả tab (`docs/giao-dien-va-phan-quyen.md`) |
| 18/12/2026 | Phản biện kiến trúc trang: làm 2 mục được duyệt — link mở thẳng tab (`#bct`, `#ns-noiquy`…, `docs/giao-dien-va-phan-quyen.md` mục "Link mở thẳng tab") và bỏ chỉ tiêu lưu trình duyệt (CLAUDE.md). `mobile.html` giữ (anh Khanh: dùng nhiều) |
| 18/12/2026 | Tab 3 tách 2 sub-tab: 3.2 Radar chỉ số Dịch vụ (`chiso_dv.html`, `docs/module-chisodv.md`); tab 9 thêm tab con 7 Radar xưởng (`docs/module-kqkd.md`) |
| 18/12/2026 | KQKD (tab 9): thêm kỳ T11/2026, thẻ Lưu ý 5 "Số liệu cần lưu ý khi đọc", đánh số 6 tab con (push 03f25fbf, 7672b474; `docs/module-kqkd.md`) |
| 15/12/2026 | Bỏ việc "Báo cáo tuần W47 chốt 25/11" (tuần đã qua; anh Khanh đồng ý, rà soát 14/12 #8) |
| 15/12/2026 | Chấm công: sửa giao diện theo chấm điểm Giao diện 1 (6,5/10): nút lọc cao 25px bo 6px, rê chuột xem giờ chấm, dòng chi tiết lên trên bảng, bỏ chữ lặp và "(chưa rõ)" trong nhóm chưa khớp |
| 11/12/2026 | Chấm công: chỉ còn bảng công tháng + nút chi nhánh/phòng ban kèm số người; `.gs` đọc thêm folder `_thang truoc`, bỏ qua folder HCNS (docs/module-chamcong.md). Chờ dán `.gs` |
| 11/12/2026 | Chấm công: bảng công tháng (người × ngày, chuyển tháng theo lịch), giữ khối Trong ngày, bỏ xu hướng/phòng ban/NV; `.gs` giữ 2 tháng + sửa ngày đảo (docs/module-chamcong.md). Chờ dán `.gs` vào Apps Script |
| 09/12/2026 | Chuyển `2. Dat hang/` (33 file) và `docs/quy-tac-dat-hang.md` sang project Drive `36. Dat hang` (README = quy tắc đặt hàng); việc đặt hàng, CV 04 chuyển STATUS sang đó |
| 07/12/2026 | Bỏ việc "Đặt bổ sung T10 (23 xe)": T10, T11 không đặt bổ sung (anh Khanh xác nhận, rà soát 07/12 #8) |
| 05/12/2026 | Chính sách HTV: thêm CV 165/2026 (thúc đẩy bán hàng T12, 01–31/12), đánh dấu quan trọng; `POLICY_LATEST_UPDATE` = 04/12 |
| 05/12/2026 | Lợi nhuận xe: khách chưa có xe lấy giá bán thực tế từ DS NỢ XE (chờ dán script); thêm chương trình T12 (CV 165, Tucson Hybrid 52,954tr) vào bảng mức hỗ trợ; xe Tucson Hybrid BL trước hiện 1,6% do ước theo xe NT T11 |
| 04/12/2026 | Giả định đặt hàng: thay đợt bổ sung T11 bằng kế hoạch T12 – NT không đặt, ĐL 5, PY 7 (12 xe; `DAT_HANG_ORDERS[]`, `docs/module-hanghoa.md`) |
| 01/12/2026 | BC Bán hàng bảng 8 Vinh danh TVBH: thêm số xe đã xuất hóa đơn (chữ xanh) cạnh số ký, dạng Ký/Xuất; xếp hạng vẫn theo ký |
| 01/12/2026 | Tab 1–3 và bản điện thoại (`index.html`, `mobile.html`): số đổi font JetBrains Mono → Be Vietnam Pro (số đều cột) vì số 0 có chấm giữa dễ nhầm số 8; số khung (VIN) giữ font mono |
| 30/11/2026 | HTV im lặng với CV 04 (23/11); HTV không cho đặt KCK do chưa đặt đủ 1,5 tháng chỉ tiêu – cần lưu ý (anh Khanh, rà soát 30/11 #15). Tab MKT 5.3 mục 3: hiện video TikTok TVBH đối thủ |
| 28/11/2026 | Tab 3 "BC Dịch vụ" nhúng Tổng hợp trang tra cứu GTGT thay Power BI; Power BI chuyển tab 10 (chỉ Admin) (docs/giao-dien-va-phan-quyen.md) |
| 26/11/2026 | CRM (tab 7) sửa theo chấm Giao diện 1 (5,9/10): biểu đồ 3 hết tràn, màu phễu/trạng thái về dải màu nhấn, bỏ chữ đậm và màu xanh ở cột tên/Ký HĐ, rút chú thích; `giao-dien-1.css`: ô bảng in đậm sẵn về 400, nút lọc cao 36px |
| 25/11/2026 | BC Bán hàng: Palisade LX3 (All New Palisade Hybrid) bỏ khỏi bảng 9/10/11 theo CV 82, CV 125 mục 2.3 (T11: báo bán 30 → 22, Q4 75 → 66); thêm bảng 12 theo dõi riêng LX3 (báo bán T10–T12, năm; Tồn/BO/LXX; danh sách xe đã phân khách); xem `docs/module-hanghoa.md` |
| 24/11/2026 | Đặt hàng T11: đã gửi HTV CV 04/2026/CV-BHTT (23/11, ký số) – không đặt 19 xe còn thiếu, giãn giao 17 xe BO đến 31/12 (chị Đào chốt); mẫu đầu văn bản HTV chốt theo CV 04 (skill `van-ban-word` I-C); xem `2. Dat hang/T11 BS/Ghi chu dam phan HTV T11.md` |
| 24/11/2026 | Báo cáo tuần: đã dán `TinThanh_BaoCaoTuan_Sync.gs` mới (giờ chốt W47 17h30 thứ 4 25/11). Tab Hàng hóa: ô Tổng giữ nguyên gồm xe Nhà máy cho mượn (anh Khanh chốt) |
| 23/11/2026 | Báo cáo tuần: W47 đổi giờ chốt sang 17h30 thứ 4 25/11 (24/11 nghỉ lễ, chỉ tuần này) — thêm `CHOT_DOI` trong script, chưa dán; xem `docs/module-baocaotuan.md` mục Lịch tuần |
| 23/11/2026 | KQKD: bỏ dòng tiêu đề đầu và câu nhận xét, biểu đồ lợi nhuận ghi số từng tháng (nhãn nền tối chữ trắng); chờ chạy lại `bh_kqkd.py` với mật khẩu thật |
| 23/11/2026 | Chính sách HTV: thêm CV 157 (khai báo bán lẻ, giao xe, bảo hành DMS), CV 158 & 159 (hỗ trợ lãi suất, 3 gói ưu đãi T11), CV 161 (hỗ trợ thanh toán đặt hàng T11); `POLICY_LATEST_UPDATE` = 20/11 |
| 23/11/2026 | KQKD (tab 9) chuyển sang Giao diện 1 sau chấm điểm 5,2/10: `kqkd.html` (font Inter, màu, khung mật khẩu) + khối ghi đè trong `dash_kqkd_khung.html`, STT bảng Xếp hạng, màu sơ đồ dòng tiền; chờ chạy lại `bh_kqkd.py` với mật khẩu thật rồi push; xem `docs/module-kqkd.md` |
| 22/11/2026 | Nhân sự: bỏ dòng cảnh báo hợp đồng đầu trang |
| 22/11/2026 | Nhân sự (4.1): bỏ mục "Điểm nóng nhân sự" (trùng bảng 1), các mục sau đánh lại số; danh sách HĐ không tô đỏ dòng đã hết hạn; xem `docs/module-nhansu.md` |
| 22/11/2026 | Tab 4–9: thêm lại cột STT cho mọi bảng danh sách (người dùng chốt, thay quyết định bỏ STT 21/11), tự đánh bằng CSS trong `giao-dien-1.css`; sửa chung sau chấm điểm (ô trống "–", bỏ kẻ dọc/chữ nghiêng, chữ SVG 12px, 4 nhãn lệch màu); xem `docs/giao-dien-va-phan-quyen.md` |
| 22/11/2026 | Tab 4–9 chốt 3 cỡ chữ 12 / 13 / 16px (chữ phụ / nội dung / tiêu đề khối), số thẻ chỉ số 26px: sửa `giao-dien-1.css`, chamcong, fbads; quy chuẩn ở QUY_CHUAN.md (Giao diện 1) |
| 22/11/2026 | Chấm công (4.2) sửa theo chấm điểm Giao diện 1 (5,7/10): bảng 2–3 lưới 2 cột, biểu đồ hàng riêng, số chi nhánh 26px, bỏ ngày/màu cam ở tiêu đề, màu biểu đồ xanh–xám, số thập phân dấu phẩy, "Đi trễ" thống nhất; `giao-dien-1.css`: tiêu đề nhỏ 14px, ô số/giờ 36px, bỏ chữ nghiêng |
| 21/11/2026 | FB Ads mục 6 "Quy ước đặt tên": còn 3 cỡ chữ (16/14/12–13px), khối công thức thành nhãn nền nhạt, ví dụ 14px; quy chuẩn Giao diện 1 thêm "tối đa 3 cỡ chữ trong một khối" |
| 21/11/2026 | Tab 4–9 đợt 2: sửa chung `giao-dien-1.css` (ô tìm kiếm, màu nhấn, nhãn, chữ ≥ 12px), FB Ads ghi số kiểu Việt, bỏ cột STT/"Hôm nay"/emoji; chấm lại tăng 0,8–2,0 điểm/trang; xem `docs/giao-dien-va-phan-quyen.md` |
| 21/11/2026 | Tab 4–9 chuyển sang "Giao diện 1 – tinh tế", chỉ dùng trên máy tính: thêm `giao-dien-1.css`, nạp vào 9 trang module tab 4–7 ; xem `docs/giao-dien-va-phan-quyen.md` mục "Quy ước giao diện chung" |
| 11/11/2026 | Tab Hàng hóa (`index.html`): ô LXX và Đã phân xe cộng xe LXX đã khớp khách DS nợ, ô LXX ghi "(N đã phân xe)"; bảng Thực hiện chỉ tiêu chuyển khách đó sang cột Đã phân xe; mobile giữ nguyên; xem `docs/module-hanghoa.md` mục "LXX đã phân khách" |
| 11/11/2026 | Tucson Hybrid 3 chi nhánh đã xong; Palisade LX3 (ký HĐ đến 31/10) bỏ theo dõi, admin đã báo cáo HTV |
| 11/11/2026 | Đã gửi email HTV xin gia hạn đặt đủ tồn tối thiểu CV157 đến 20/11; chờ HTV phản hồi |
| 10/11/2026 | Trang Chính sách: thêm CV 59 (thanh toán đơn hàng T7–T12), CV 80 (phân bổ LX3, kèm thư 16/10, 31/10, 10/11), CV 82 (thưởng KD loại LX3), CV 61 & 103 (chi trả thưởng TVBH, PGBank), CV 33 (giữ xe sửa chữa lớn), CV 109 (điều kiện, hồ sơ thưởng DV-PT); PDF chép vào `1. Chinh sach 2026` |
| 10/11/2026 | Đặt bổ sung T11 theo file chi nhánh (`2. Dat hang/T11 BS/`): NT 9, ĐL 7, PY 2 (Creta N Line Đỏ, Tucson XĐB Đỏ); thay bảng Giả định đặt hàng |
| 10/11/2026 | Palisade Hybrid: chị Đào giữ nguyên đơn (thừa xe có thể bán ngang ra Bắc, theo anh Sơn HTV), bỏ CV xin giảm; HTV yêu cầu đặt đủ tồn tối thiểu CV157 (49 xe) mới trả Palisade; dự kiến được trả 18–19 xe (70% Cali 7 chỗ, 30% Cali 8 chỗ, anh Nam báo) |
| 09/11/2026 | Tab Hàng hóa: ô KPI BO và Tổng hiện số LX3 trong ngoặc như ô Xe nợ (BO 105 gồm 61 LX3) |
| 09/11/2026 | Báo cáo tuần NT: link bị hạ về chỉ xem (chi nhánh nhập ẩn danh qua link nên không nhập được T45) → mở lại "ai có link đều sửa được"; PY vẫn mở sửa |
| 08/11/2026 | Báo cáo tuần: chỉ tiêu doanh thu DV tự lấy chỉ tiêu nội bộ từ Dropbox (`chitieu_dv.json`), thay ô nhập tay; xem `docs/module-baocaotuan.md` mục "Chỉ tiêu" |
| 05/11/2026 | Lợi nhuận gộp: tác vụ 6h lỗi `KeyError: 11` (`muc_ho_tro_htv.py` chưa có bảng T11), đã sửa, từ 06/11 chạy bình thường; xem `9. KQKD/README.md` quyết định 05/11 |
| 05/11/2026 | BO dự kiến xác nhận (ngày XN sau hôm nay) chuyển sang Chờ XN, bỏ khỏi BO ở mọi bảng: BO 66, Chờ XN 31; xem `docs/module-hanghoa.md` |
| 05/11/2026 | Kế hoạch T11: NT giảm 1 Tucson XĐB Đỏ + 1 Trắng → 12 xe (NT 5 · ĐL 7); đã sửa bảng Giả định đặt hàng |
| 04/11/2026 | Kế hoạch T11: NT, ĐL gửi đề xuất đặt hàng (14 xe: NT 7 · ĐL 7), PY không đặt; đưa vào bảng Giả định đặt hàng, xoá các phương án T10; xem `docs/module-hanghoa.md` |
| 04/11/2026 | HTV bỏ quy định kẹp Creta N Line CBU với CKD; đã sửa `docs/quy-tac-dat-hang.md` mục 6 và trang Quy tắc đặt hàng |
| 02/11/2026 | KCK: cập nhật tay từ file HTV gửi 02/11 (link SharePoint vẫn bản 20/10): thêm Tucson Hybrid FWD, Creta CKD Cao cấp/Đặc biệt, bớt Santafe Turbo Calligraphy Đen; xem `docs/cap-nhat-thu-cong.md` |
| 02/11/2026 | Tucson Hybrid: HTV yêu cầu đặt trong T11 (hạn 17h 02/11, không đặt thì cắt KM T11, ngưng giao LX3); chị Đào duyệt NT, ĐL, PY mỗi nơi 1 xe Trắng |
| 02/11/2026 | Trang Chính sách: thêm CV 139/2026 (Tucson Hybrid), CV 157/2025 (tồn kho + B/O ≥ 1,5 tháng, thay CV 449/2024) |
| 02/11/2026 | Palisade LX3: hết hạn ký HĐ 31/10, phòng bán hàng chưa cập nhật số khách đã ký |
| 02/11/2026 | Lợi nhuận gộp: `loinhuan.json` làm mới theo dữ liệu 02/11 (đứng từ 23/10, nên xe admin sửa chưa lên); từ nay tự làm mới 6h hằng ngày, xem `docs/module-loinhuan.md` |
| 01/11/2026 | Báo cáo tuần: thử gộp số liệu + nhận định theo bộ phận rồi bỏ (anh Khanh không duyệt), giữ bố cục cũ; mặc định mở tuần đang diễn ra, bỏ mục "sau giờ chốt"; doanh thu DV = doanh thu nội bộ; xem `docs/module-baocaotuan.md` |
| 01/11/2026 | Báo cáo tuần: chốt và áp đủ chuẩn Giao diện 1 – tinh tế (Inter, màu trung tính, cỡ chữ 14/16/24; thay quy ước 20/10, 28/10); đã sửa chữ "Chưa trả lời" đủ tương phản, lỗi nhập liệu tô vàng, mục 7 chia 3 nhóm, khối 1.3 Nhân sự gọn, biểu đồ vẽ theo bề rộng thật, khung 1280px; xem `docs/module-baocaotuan.md` |
| 01/11/2026 | Báo cáo tuần: hoàn tất các mục còn lại của đánh giá Giao diện 1 (danh sách tổng quan trên điện thoại, vùng bấm 40px, bo góc 8px, ngày dd/mm, ô trống "–"); xem `docs/module-baocaotuan.md` |
| 31/10/2026 | Báo cáo tuần: sửa giao diện theo đánh giá Giao diện 1 (hết tràn ngang điện thoại, bỏ đậm 600, dòng tóm tắt việc 2 mẩu, bỏ viền màu và biểu tượng, bớt màu KPI, đầu bảng nền nhạt); xem `docs/module-baocaotuan.md` |
| 31/10/2026 | Báo cáo tuần: chốt 3 file — NT (gồm Phan Rang, bán hàng PR do Duy báo cáo), PY, ĐL (gồm Bảo Lộc); không tạo file riêng PR, BL; xem `docs/module-baocaotuan.md` |
| 31/10/2026 | Báo cáo tuần: thêm hàm `taoFileDaLat()` tạo file Đà Lạt bằng cách chép file Phú Yên (đã tách VP, GMT+7) rồi xoá dữ liệu; xem `docs/module-baocaotuan.md` mục Tách Văn phòng |
| 30/10/2026 | Tab MKT thêm mục 5.3 KM đối thủ (`km_doi_thu.html` + `km_doi_thu.json` từ project 16); xem `docs/module-kmdoithu.md` |
| 29/10/2026 | Báo cáo tuần Phú Yên: thêm khối Công nợ bảo hiểm (biểu đồ theo tuần từ `congno.json`, điểm đầu 16/10); xem `docs/module-baocaotuan.md` |
| 28/10/2026 | Nhân sự, Chấm công: dựng lại bố cục (KPI → so sánh chi nhánh → bất thường/xu hướng luôn hiện, chi tiết thu gọn; Phan Rang tách riêng; tuổi/thâm niên theo nhóm); đổi quy tắc thu gọn, xem `docs/giao-dien-va-phan-quyen.md` |
| 28/10/2026 | Mục 4 (Nhân sự, Chấm công, Nhà cung cấp, Quy định nội bộ): sửa theo đánh giá UX lần 2 (font biểu đồ, KPI kiểu chung, nhãn chỉ tô khi cần chú ý, bỏ emoji, độ rộng cột) |
| 28/10/2026 | Báo cáo tuần: doanh thu DV "Thực hiện" tự động từ `13. DV - Master Data/Doanh thu.xlsx` (Giá trị trước thuế, gồm xe ngập, theo ngày thanh toán; chỉ tiêu vẫn nhập tay); biểu đồ HĐ ký đổi sang tuần T2–CN như tuần báo cáo; chưa push, chờ dán script; xem `docs/module-baocaotuan.md` |
| 28/10/2026 | Tiêu đề mục tab Hàng hóa đổi theo kiểu tab Bán hàng (chữ thường, màu nhấn, bỏ emoji); cảnh báo xe bán ngang giữ màu |
| 28/10/2026 | Chuyển xong các trang module sang `chung.css` (MKT, Quảng cáo FB, Chấm công, Nhân sự, Chính sách, Quy định); Báo cáo tuần, Lợi nhuận, KQKD chỉ đồng bộ font/màu; xem `docs/giao-dien-va-phan-quyen.md` |
| 28/10/2026 | Đánh giá lại giao diện toàn hệ thống (CRM 5,8 → 7,3/10); chữ phụ đậm hơn (`--muted #5E6E8A`, cả index); chung.css thêm bảng nhẹ, nhãn trung tính, tên nhãn cũ; sửa biểu đồ CRM; chuyển trang Nhà cung cấp sang chung.css |
| 27/10/2026 | Chốt chuẩn giao diện mới theo tab Hàng hóa / Bán hàng, file chung `chung.css`; chuyển trang CRM trước (sửa sót Very Hot, cột ngày chưa cập nhật khách Hot, tách nguồn theo TVBH, thiếu Nguồn); xem `docs/giao-dien-va-phan-quyen.md`; đã push 27/10 |
| 27/10/2026 | Chị Đào duyệt đặt bổ sung T10: 23 xe theo đề xuất 3 chi nhánh (NT 9 · ĐL 9 · PY 5, folder `2. Dat hang/T10 L2 v2/`); bảng Giả định đặt hàng PA5 đã push |
| 27/10/2026 | Đồng bộ phong cách 5 trang module (Nhân sự, Chấm công, Quảng cáo FB, CRM, MKT): màu chữ phụ, bộ màu nhãn chung, tiêu đề mục chữ thường 15px, ngày dd/mm/yyyy, màu chi nhánh theo BC Bán hàng; quy ước ghi ở `docs/giao-dien-va-phan-quyen.md`; đã push 27/10 |
| 27/10/2026 | Đã tách sheet Văn phòng Nha Trang (KT 3, CSKH 4, HCNS 15 việc); push trang Báo cáo tuần hiện nhóm CSKH / Kế toán / HCNS |
| 27/10/2026 | Đã tách sheet Văn phòng Phú Yên (CSKH 12, HCNS 8 việc, giữ mã VP-); hiện lại cột E (ô Mã tiếp theo), xoá nội dung Lĩnh vực ở NT + PY; xem `docs/module-baocaotuan.md` |
| 27/10/2026 | Chốt tách sheet Văn phòng báo cáo tuần thành CSKH / Kế toán / HCNS (nhận định VP viết chung), làm Phú Yên trước; đã viết script + sửa web (chưa push); xem `docs/module-baocaotuan.md` |
| 27/10/2026 | Tab Admin: thẻ bot đổi tên "Bot và hệ thống agent", thêm nút "Hệ thống agent →" (`http://localhost:8765/he-thong`, Project A `dashboard/he_thong_agent.py`); repo chỉ chứa địa chỉ localhost; xem `docs/giao-dien-va-phan-quyen.md` |
| 27/10/2026 | Tab 4 HCNS: sửa giao diện Nhân sự + Chấm công theo đánh giá UX (ngày dd/mm/yyyy, tương phản chữ, cảnh báo HĐ hết hạn lên mục 1, đánh số mục tự động…); đã push; xem `docs/module-nhansu.md`, `docs/module-chamcong.md` |
| 26/10/2026 | Thêm tab 9 "KQKD" (Đánh giá KQKD chi nhánh, chỉ Admin + nhóm TGĐ), số liệu mã hóa bằng mật khẩu KQKD trong `kqkd.enc.json`; bỏ thẻ link claude.ai trong tab Admin; xem `docs/module-kqkd.md` |
| 26/10/2026 | Xong rà soát bán hàng/quyết định đặt bổ sung (20/10), chốt Báo cáo tuần 42 và họp giao ban 21/10 (người dùng xác nhận) |
| 25/10/2026 | Tab MKT › Quảng cáo FB: thêm panel 6 "Quy ước đặt tên chiến dịch" (mẫu `CHI NHÁNH CHƯƠNG TRÌNH KỲ XE ghi chú`, ví dụ cỡ lớn); đã push 27/10; xem `docs/module-fbads.md` |
| 25/10/2026 | Tab Admin: thêm thẻ "Đánh giá KQKD chi nhánh" (nút mở trang claude.ai riêng tư của Project A 9. KQKD); repo chỉ chứa link, không số liệu; xem `docs/giao-dien-va-phan-quyen.md` |
| 25/10/2026 | Tab Admin: thêm thẻ "Chi phí bot Telegram" (nút mở `http://localhost:8765/`, trang chi phí chạy trên máy anh Khanh, Project A `dashboard/trang_chi_phi.py`); repo chỉ chứa địa chỉ localhost, không mã tài khoản hay số liệu; xem `docs/giao-dien-va-phan-quyen.md` |
| 23/10/2026 | Đổi thẻ 12 thành ô KPI "Lợi nhuận gộp" cạnh Bảo Lộc (tab 2); bấm mở cửa sổ nổi chứa danh sách (loinhuan.html?tab=ky); vẫn quyền `ln` |
| 23/10/2026 | Chuyển "Lợi nhuận xe" từ tab 9 riêng thành thẻ 12 trong tab 2 BC Bán hàng (`#ln-card`, vẫn quyền `ln`: Admin, GĐ/PGĐ, Bán hàng; MKT thấy tab 2 nhưng không thấy thẻ); gỡ tab 9 |
| 23/10/2026 | Thêm tab 9 "Lợi nhuận xe" (`loinhuan.html` + `loinhuan.json`): bản đồ lợi nhuận gộp từng xe 2026, 2 tab con theo báo bán / theo ngày ký; khoá quyền `ln` chỉ Admin, GĐ/PGĐ, Bán hàng (xem docs/module-loinhuan.md; dữ liệu nhạy cảm nằm trong repo công khai, anh Khanh chấp nhận) |
| 23/10/2026 | Trang Chính sách: thêm All New Palisade CKD (CV 125 giá/thanh toán, CV 126 tặng bảo hiểm PVI, TVBH 2,5tr; hạn ký HĐ 31/10), CV 159 thanh toán Q2 (Inactive); CV 125 xác nhận LX3 không tính thưởng kinh doanh; đã push |
| 22/10/2026 | Đã thông báo QĐ 03.26 cho nhóm GĐBH (nhấn mạnh chia chi phí) và nhóm Kế toán; trả lời góp ý của Loan về trùng lãi nội bộ, chờ Loan gửi quy định cũ (nếu có) để rà soát |
| 21/10/2026 | Ban hành Quy định xử lý xe tồn kho lâu và điều chuyển xe, Số 03.26, hiệu lực 21/10/2026 (TGĐ duyệt nguyên văn v8); bản gốc `3. Chính sách nội bộ/23. QD 03.26 Xu ly xe ton kho lau.docx`, đã thêm vào trang Quy định nội bộ; xem `G:\My Drive\1. Project A\0. Quy dinh\xu-ly-kho-ton-lau.md` |
| 20/10/2026 | Đã gửi TGĐ dự thảo Quy định xử lý kho tồn lâu v8 (sửa 17/10: lãi và vận chuyển tính khi bán xe theo số ngân hàng, 8%/năm chỉ để minh họa; phụ lục số liệu 17/10); xem `G:\My Drive\1. Project A\0. Quy dinh\xu-ly-kho-ton-lau.md` |
| 19/10/2026 | Tab BC tuần mở cho mọi tài khoản đã đăng nhập (trưởng BP cùng xem để họp giao ban); xem `docs/giao-dien-va-phan-quyen.md` |
| 17/10/2026 | Trang Chính sách: thêm 11 mục từ 12 công văn HTV T1–T6/2026 (722+723+bổ sung T1, T2, IONIQ 5, 73, 143 Custin, 151 Stargazer FL, 162, 3, 26, 27), PDF ở thư mục Drive `1. Chinh sach 2026`; đã push |
| 17/10/2026 | Báo cáo tuần đổi lịch (anh chốt, từ tuần 42): tuần T2–CN số tuần ISO, đổi 0h thứ 2; thứ 2 BP chốt, 17h thứ 3 chốt + lưu bản chốt (`bct_luu/`), thứ 4 họp; web có ô chọn bản đã chốt. Xem `docs/module-baocaotuan.md` mục "Lịch tuần báo cáo & bản chốt" |
| 17/10/2026 | Báo cáo tuần: đã chia sẻ file cho Nha Trang, Phú Yên và gửi hướng dẫn; sheet 6 nhãn tuần tự tính, bỏ khối nhập tay lượt xe; Nha Trang đã nhập 4 việc |
| 17/10/2026 | Lượt xe DV tự động chạy: `dichvu.json` từ Master Data (49.136 lệnh, 12/09/2025–17/10/2026, NT/PY/ĐL/BL); NT T39 khớp số nhập tay (BD 18,0 so với 18,17) |
| 17/10/2026 | Báo cáo tuần sheet 6: nhãn tuần tự tính; lượt xe DV chuyển sang tự động từ Master Data (cap_nhat.vbs tự chép lên Drive, `TinThanh_DichVu_Sync.gs` đọc sheet PBI mỗi giờ); xem `docs/apps-script.md` |
| 17/10/2026 | Báo cáo tuần: tạo Google Sheet Nha Trang + Phú Yên từ file mẫu, xoá dữ liệu DEMO, đặt lại `baocaotuan.json`, sửa múi giờ GMT+7 (tuần báo cáo đổi đúng 10h T7); xem `docs/module-baocaotuan.md` |
| 16/10/2026 | Trang Chính sách: 5 công văn CV 45, 72, 86, 113, 114 chuyển sang thư mục chung `1. Chinh sach 2026` trên Drive, đổi link sang từng file |
| 16/10/2026 | Thêm 5 chính sách HTV vào trang Chính sách (CV 45, 72, 86 chương trình T7–T9; CV 114 T10 gồm chương trình riêng Creta; CV 113 Venue), link thư mục Drive `Chinh sach ho tro HTV`; chưa commit/push, chờ anh Khanh xem |
| 13/10/2026 | HTV đồng ý tạm dừng đặt bổ sung T10 theo công văn ngày 10/10; vẫn rà soát bán hàng 20/10 như đã cam kết |
| 10/10/2026 | Đã gửi công văn cho HTV xin tạm dừng đặt bổ sung T10 (`CV de nghi tam dung dat hang bo sung T10.pdf`); chờ HTV phản hồi |
| 10/10/2026 | Soạn công văn gửi HTV xin tạm dừng đặt bổ sung T10 (thị trường chưa tăng: HĐ ký mới Q2 57, Q3 54 xe/tháng; tồn + đã đặt 112 xe ≈ 2,1 tháng), cam kết rà soát 20/10. Giả định đặt hàng: thêm PA4 (20 xe + 3 Creta chờ XN) |
| 09/10/2026 | Xe chưa BC DMS: cột đề xuất đặt hàng lấy theo Chờ XN (bỏ Palisade), bỏ cột Ngập nước. Chỉ tiêu T10 +1 xe mỗi đại lý (NT 41, ĐL 29, PY 14). Viết quy tắc đặt hàng (`docs/quy-tac-dat-hang.md`); soạn dự thảo Quy định xử lý kho tồn lâu + công nợ nội bộ |
| 08/10/2026 | Creta: bỏ chữ "FACELIFT" khỏi mọi phiên bản; tách phiên bản CKD theo màu có chữ "CKD" (vd. "Trắng CKD" → "1.5 ĐẶC BIỆT CKD", màu Trắng), chữ CKD tô xanh đậm — index + mobile |
| 07/10/2026 | Giả định đặt hàng: PA3 viết lại = PA2 với Creta N Line NT có 3 CKD; ô hạn mức CKD/CBU chỉ xét N Line → 47 xe, đủ hạn mức |
| 06/10/2026 | Giả định đặt hàng: nhiều lần cập nhật L1/L2 theo file chi nhánh; thêm cột tốc độ bán 90 ngày, nút ẩn/hiện chi nhánh |
| 06/10/2026 | Xe chưa BC DMS: thêm cột 9–12 (đề xuất đặt hàng PA2, tốc độ bán) |

## Việc đã xong

### Lưu trữ 19/10/2026

- [x] Chốt phương án đặt hàng T10 với HTV (đã đặt, HTV xác nhận gần hết)
- [x] Soạn công văn xin tạm dừng đặt bổ sung T10 (`2. Dat hang/CV de nghi tam dung dat hang bo sung T10 v3.docx`)
- [x] Gửi công văn xin tạm dừng đặt bổ sung T10 cho HTV (10/10/2026; bản gửi: `2. Dat hang/CV de nghi tam dung dat hang bo sung T10.pdf`, số CV: _cập nhật_)
- [x] Theo dõi phản hồi của HTV về công văn → HTV đồng ý tạm dừng đặt bổ sung T10 (13/10/2026)
- [x] Báo cáo tuần: đưa Nha Trang + Phú Yên lên Google Sheet (17/10/2026; file mẫu DEMO giữ riêng, không đồng bộ)
- [x] Báo cáo tuần: đặt múi giờ GMT+7 cho 2 file (file mẫu để GMT+0 → tuần đổi lúc 17h); đã ra tuần 42
- [x] Báo cáo tuần: chia sẻ file + hướng dẫn cho GĐCN, trưởng BP Nha Trang và Phú Yên (17/10/2026)
- [x] Báo cáo tuần sheet 6: nhãn tuần tự tính (17/10/2026)
- [x] Lượt xe DV tự động: thư mục Drive `13. DV - Master Data` (tinthanhgroup123), cài `TinThanh_DichVu_Sync.gs`, `dichvu.json` có dữ liệu đến 17/10 (17/10/2026)
- [x] Bỏ khối nhập tay lượt xe ở sheet 6 (17/10/2026)
- [x] Chia sẻ thư mục `13. DV - Master Data` cho admin (17/10/2026)
- [x] Báo cáo tuần lịch mới (từ tuần 42): đã chạy `apDungLichMoi` (ngày báo cáo chuyển 10/10 lúc 18:10), push `baocaotuan.html` (17/10/2026)
- [x] Trang Chính sách: thêm 12 công văn chương trình T1–T6/2026, Custin, Stargazer FL, IONIQ 5, CV 27 (17/10/2026, đã push)

### Lưu trữ 25/10/2026

- [x] Trình TGĐ dự thảo "Quy định xử lý kho tồn lâu" (`2. Dat hang/Quy dinh xu ly kho ton lau v8.docx`) (20/10/2026)
- [x] Quy định xử lý xe tồn kho lâu: TGĐ duyệt nguyên văn v8, ban hành Số 03.26 ngày 21/10/2026; đưa lên Drive và trang Quy định nội bộ (21/10/2026)
- [x] Báo cáo tuần: mở tab BC tuần cho mọi tài khoản đã đăng nhập (19/10/2026)

### Lưu trữ 26/10/2026

- [x] 20/10/2026: rà soát bán hàng, quyết định đặt bổ sung
- [x] 19/10/2026: kiểm tra số liệu tự động tuần 42 lên web; 20/10 sau 17h: kiểm tra bản chốt tuần 42

### Lưu trữ 02/11/2026

- [x] Báo cáo tuần: dán `TinThanh_DichVu_Sync.gs` mới (đọc thêm Doanh thu.xlsx) vào script.google.com, chạy ▶ `dichVuSyncNgay`, kiểm tra `dichvu.json` có `doanhThu`; push `baocaotuan.html` (doanh thu DV tự động, tuần HĐ T2–CN)
- [x] Chuyển các trang module sang `chung.css` (28/10/2026; Báo cáo tuần, Lợi nhuận, KQKD chỉ đồng bộ font và màu)
- [x] Tiêu đề tab Hàng hóa đổi theo kiểu tab Bán hàng (28/10/2026); anh Khanh xem trên web, không đẹp thì trả lại bằng git revert
- [x] Báo cáo tuần: tách sheet Văn phòng thành CSKH / Kế toán / HCNS — Phú Yên (đã tách, dữ liệu đồng bộ đủ 20 việc)
- [x] Báo cáo tuần: tách Văn phòng Nha Trang (KT 3, CSKH 4, HCNS 15 việc), push trang `baocaotuan.html` mới

### Lưu trữ 11/11/2026

- [x] Kế hoạch T11: NT 5 · ĐL 7 đã đặt (07/11)
- [x] Máy phụ: tạo token GitHub `.projecta/github_bh.json` (02/11, kiểm tra token đọc được repo)
- [x] Đã đăng ký tác vụ `ProjectA - Loi nhuan BH` (làm mới `loinhuan.json` 6h hằng ngày); log chạy được từ 03/11

### Lưu trữ 11/11/2026

- [x] (Xong, anh Khanh báo 11/11) Tucson Hybrid (CV 139/2026): 3 chi nhánh đặt mỗi nơi 1 xe Trắng; theo dõi HTV xác nhận, cọc 15% trong 5 ngày làm việc, bảo lãnh/LC 85% trong 7 ngày làm việc
- [x] (Bỏ theo dõi, admin đã báo cáo HTV – 11/11) Palisade LX3 (CV 126): rà khách đặt xe đến 16/10, ký HĐ chính thức trước 31/10/2026 để được tặng bảo hiểm PVI và thưởng TVBH

### Lưu trữ 24/11/2026

- [x] Đặt bổ sung T11 (18 xe: NT 9 · ĐL 7 · PY 2): đã đặt, tháng 11 tổng 30 xe

### Lưu trữ 27/12/2026

- [x] Lợi nhuận xe – khách ký chưa có xe: đã dán `TinThanh_AutoSync.gs` bản 05/12 (26/12/2026), DS NỢ XE có giá bán 22/26, quà 19, chi phí KM 11
