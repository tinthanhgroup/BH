# Module CRM

`TinThanh_CRM_Sync.gs` → `crm.json` → `crm.html` (nhúng iframe trong sub-tab 2.2 "CRM" của tab 2 `index.html`, từ 18/12/2026)

## Nguồn dữ liệu

**1 Google Sheet do CRM Bizfly tự động xuất ra** (không phải Sheet nội bộ công ty tạo tay): `https://docs.google.com/spreadsheets/d/1PBJMEPf0O3RmInaDkDpI_q8MFYkwbhU5QgXNSeZEwJo`, tab "Trang tính1". Mỗi khi có thay đổi trên CRM (đổi tiến trình, đổi nhân viên phụ trách, đổi chi nhánh...), Bizfly **ghi thêm 1 dòng mới** vào Sheet — **đây là log sự kiện, KHÔNG phải 1 dòng/khách hàng**. Cùng 1 khách hàng (cùng "Ngày tạo") có thể xuất hiện hàng chục dòng chỉ trong vài giờ.

Header thật nằm ở **hàng 2** (hàng 1 chỉ là tiêu đề nhóm cột gộp như "Thông tin cơ bản", "Nhân sự phụ trách"...) — script tự dò hàng chứa đúng cột "Tên khách hàng" để xác định header, không phụ thuộc số hàng phía trên.

Cột dùng: *Tên khách hàng, Số điện thoại, Ngày tạo, Ngày cập nhật, Tiến trình, Model, Nhân viên, Chi nhánh, Trạng thái khách hàng, Nguồn, Nhóm nguồn*. Ngày tạo/Ngày cập nhật dạng chuỗi `"HH:mm:ss dd/MM/yyyy"` (giờ trước ngày sau — khác định dạng `dd/MM/yyyy` của các module khác, đã viết hàm parse riêng `parseVNDateTime_CRM_`/`parseVNDateTime` cho đúng).

## Xử lý dữ liệu trong `TinThanh_CRM_Sync.gs`

1. **Dedup theo SĐT chuẩn hóa** (`normalizePhone_CRM_`: bỏ ký tự không phải số, quy `+84`/`84` đầu về `0`; ô có nhiều SĐT nối bằng `|` chỉ lấy số đầu) — trong các dòng log cùng 1 SĐT, lấy dòng có "Ngày cập nhật" mới nhất làm trạng thái hiện tại của khách hàng đó. Tên khách hàng có thể trùng (nhiều dòng test đều tên "test") nên **không dùng tên để dedup**.
2. **Chuẩn hóa Chi nhánh** về đúng 5 mã hệ thống (NT/ĐL/PY/PR/BL) qua `CRM_BRANCH_MAP` (so khớp không dấu/hoa-thường). Dòng nào Chi nhánh trống → **tự suy luận theo email Nhân viên**: với mỗi email, lấy Chi nhánh xuất hiện nhiều nhất trong các dòng khác của chính email đó (`buildBranchByEmail_CRM_`, tính lại mỗi lần sync — không phải bảng ánh xạ tay cố định, tự thích ứng khi có nhân viên mới hoặc đổi chi nhánh). Nếu email chưa từng gắn với chi nhánh nào thì để trống thật, không đoán (quyết định có chủ đích, đã trao đổi với người dùng — xem lịch sử chat lúc dựng module này). Field `chiNhanhSuyLuan: true` đánh dấu dòng nào đang dùng giá trị suy luận (không phải giá trị gốc từ CRM), `crm.html` hiển thị chữ xám (kèm `title` "Suy luận theo email nhân viên") ở bảng Khách Hot cho các dòng này (26/11/2026 thay in nghiêng, vì `giao-dien-1.css` tắt in nghiêng trong ô bảng).
3. **Tiến trình** (`Tiến trình` dạng `"N. Tên bước"`, N từ 1-7, bước 7 = "Đã mua xe khác/không mua nữa" kèm hậu tố `- Failed` tùy trường hợp) — dữ liệu có thể **bị ghi lùi lại** (quan sát thực tế: 1 khách đi từ "6. Ký hợp đồng" → dòng log sau lại thành "1. Bắt đầu", có thể do CRM tự động re-trigger). Vì vậy chỉ lưu **`tienTrinhMaxNum`/`tienTrinhMaxLabel` (cao nhất từng đạt)** để tính phễu chuyển đổi, không dùng tiến trình mới nhất cho việc này — tránh hiểu nhầm là khách hàng tụt hạng. Field `tienTrinh` (không có hậu tố Max) vẫn giữ giá trị mới nhất, chỉ để hiển thị tham khảo ở bảng chi tiết.
4. **KHÔNG có cờ cảnh báo "lead chưa xử lý"** — quyết định có chủ đích: CRM Bizfly đã tự xử lý việc này (có phương án chuyển lead sang TVBH khác khi không liên hệ kịp), nằm ngoài phạm vi báo cáo tổng hợp này.
5. **Dữ liệu test** (tên hoặc SĐT chứa "test", không phân biệt hoa/thường) — **không xóa/lọc ở tầng sync**, chỉ gắn cờ `isTest: true`. `crm.html` mặc định ẩn các dòng này (checkbox "Hiện cả dữ liệu test", tắt sẵn).

## Field mỗi object trong `records.leads[]`

`ten, sdt (khóa dedup, đã chuẩn hóa), sdtHienThi (giá trị gốc để hiển thị), ngayTao, ngayCapNhat, model, nhanVien, nhanVienTen (tên thật tra theo CRM_STAFF_MAP, rỗng nếu email chưa có trong roster — crm.html tự fallback hiển thị email), chiNhanh, chiNhanhSuyLuan, tienTrinh, tienTrinhMaxNum, tienTrinhMaxLabel, trangThai, nguon, nhomNguon, soLanCapNhat (số dòng log đã gộp — phản ánh mức độ tương tác/độ phức tạp xử lý), isTest`.

## Roster nhân viên (`CRM_STAFF_MAP` trong `.gs`)

Người dùng cung cấp trực tiếp danh sách 26 nhân viên (Khu vực/Chức danh/Họ tên/Email) 09/2026 — hardcode thành `CRM_STAFF_MAP` (email thường → `{ten, chiNhanh}`), **ưu tiên cao hơn** suy luận tần suất (`buildBranchByEmail_CRM_`): tra roster trước, chỉ fallback sang suy luận tần suất khi email không có trong roster (nhân viên mới chưa kịp cập nhật). Sửa tay `CRM_STAFF_MAP` khi có nhân viên mới/nghỉ việc/đổi chi nhánh — không có cơ chế tự động đồng bộ từ nguồn nào khác.

2 email trong roster gốc người dùng gửi bị lệch chính tả so với dữ liệu thực tế trên Sheet CRM (gõ tay nhầm) — đã xác nhận với người dùng và sửa `CRM_STAFF_MAP` theo đúng email trên Sheet:
- Võ Minh Nhã: dùng `minhnha2312@gmail.com` (không phải `minhha2312@gmail.com` như roster gốc).
- Võ Trịnh Chí Đức: dùng `ducvotrinhchi@gmail.com` (không phải `ducvotrinchi@gmail.com` như roster gốc).

## `crm.html`

Dùng `chung.css` (chuẩn tab Hàng hóa / Bán hàng, chuyển 27/10/2026, xem `docs/giao-dien-va-phan-quyen.md`); `<style>` riêng chỉ còn phễu, khung biểu đồ nhỏ, tooltip. Bỏ quy ước cũ "chữ CRM cố ý nhỏ hơn" (27/10/2026, người dùng duyệt theo đánh giá giao diện). 9 mục đánh số, mục 1/2/4 luôn hiện, mục 3, 5–9 là `<details>` mở sẵn (mục 8–9 mở sẵn từ 27/10/2026 vì trả lời câu hỏi quản lý: TVBH chỉ nhập lead công ty, dữ liệu thiếu).

**Thẻ KPI** (27/10/2026): Tổng lead · Hot quá 14 ngày · % thiếu Nguồn · % thiếu Model · Ký hợp đồng trên CRM. Số chỉ tô màu khi vượt ngưỡng (Hot quá hạn > 0 đỏ; thiếu ≥ 30% đỏ, ≥ 10% vàng). Chưa có thẻ so với hợp đồng thực tế (`data.json`), để làm sau nếu cần.

**Trạng thái** chuẩn hóa qua `normTT()`: bỏ dấu, bỏ khoảng trắng, giá trị ghép lấy phần đầu ("Very Hot" = Veryhot; "Hot|Warm" = Hot). Trước 27/10/2026 thiếu bước này nên khách "Very Hot" và "Hot|Warm" bị sót khỏi mục 4. Mục 5-6-7 (Nguồn/Chi nhánh/Model) gộp chung 1 hàng 3 cột (`.grid3`) cho gọn thay vì xếp dọc từng bảng riêng:

1. **Phễu chuyển đổi theo Tiến trình — từng Chi nhánh** — mỗi chi nhánh 1 phễu **hình thang** riêng (SVG thuần, một tông xanh nhạt dần theo bước `FUNNEL_COLORS`, bước "Ký hợp đồng" xanh lá `FUNNEL_WIN_COLOR`; tỷ lệ chuyển đổi ghi "n/N · %", chỉ tô đỏ khi < 25% và mẫu ≥ 5) xếp cạnh nhau trong 1 khung `.funnel-grid`, kèm bảng tỷ lệ chuyển đổi **giữa từng cặp bước liền kề** (không phải tích lũy, ghi rõ **tên đầy đủ cả 2 bước** — VD "1. Bắt đầu → 2. Báo giá chi tiết", đổi từ 09/2026, trước đó chỉ ghi tắt "Bước N→M" kèm tooltip hover) bên dưới mỗi phễu. Danh sách bước **dùng chung cho mọi chi nhánh** (union, tự suy ra từ `buildStages()` — không hardcode tên bước, không tính riêng theo từng chi nhánh) để chi nhánh nào cũng hiện đủ số bước như nhau, kể cả bước 0 lead (không bị mất bước). Chiều rộng hình thang mỗi tầng tính tích lũy (`tienTrinhMaxNum >= N`) trong phạm vi chi nhánh đó, nhưng **dùng chung 1 thang đo `globalMax`** (lấy từ chi nhánh có tổng lead cao nhất) giữa các chi nhánh — nên chi nhánh ít lead hơn thì phễu nhỏ hơn thật, không bị phóng to riêng theo max của chính nó (% trong mỗi tầng vẫn tính riêng theo tổng của chi nhánh đó, không theo `globalMax`).

   **3 mốc thời gian** (thêm 09/2026, hàm dùng chung `renderFunnel(list, gridId, lostId)`, điều phối bởi `renderFunnelPeriods()`) — lọc theo **Ngày tạo** lead (`_ngayTaoTs`), thứ tự hiển thị cố định **7 ngày → 1 tháng → all-time**: "7 ngày gần nhất" (`#funnelGrid7`) hiện thường trực (không thu gọn) vì là mốc quan trọng nhất/theo dõi hàng ngày; "1 tháng gần nhất" (`#funnelGrid30`, cắt 30 ngày) và "Toàn bộ/all-time" (`#funnelGridAll`, không lọc ngày) đều nằm trong `<details class="funnel-period-details">` thu gọn mặc định. Cả 3 đều dùng chung 1 tập bước hiển thị theo dữ liệu của chính khoảng thời gian đó (không ép buộc theo tập bước của all-time), nên số bước có thể khác nhau giữa 3 phễu nếu khoảng ngắn chưa phát sinh đủ bước.

   **Mục này CỐ Ý không áp dụng bộ lọc Chi nhánh/Nguồn/Nhân viên/Trạng thái phía trên** (giống mục 2 và 3), chỉ trừ checkbox ẩn dữ liệu test.
2. **Trạng thái khách hàng — từng Chi nhánh** (thêm 09/2026, xếp ngay sau Phễu vì cùng nhóm "theo chi nhánh") — mỗi chi nhánh 1 thanh ngang 100%-stacked (SVG thuần, hàm `renderStatusChart()`), chia theo `trangThai` (Veryhot/Hot/Warm/...). Nhãn/màu tính qua `statusLabel()`: Veryhot/Hot/Warm nhận diện không dấu (giống `trangThaiPriority()`) và luôn xếp đầu legend theo đúng thứ tự đó với màu cố định (`STATUS_FIXED_COLORS`); trạng thái khác (kể cả rỗng → nhãn "(Chưa xác định)", hoặc giá trị lạ như "Close") xếp theo tần suất giảm dần, màu lấy từ `STATUS_OTHER_COLORS` cycle. Màu tính chung trên toàn bộ dữ liệu (không tính riêng theo từng chi nhánh) để đồng nhất giữa các chi nhánh, giống cách làm màu Model ở mục 3. Chi nhánh chưa có lead nào hiện thanh xám trống thay vì ẩn hẳn. Thanh vẽ bằng `div` theo % (`.sbar`, 28/10/2026), không dùng SVG co giãn (chữ bị kéo méo). **CỐ Ý không áp dụng bộ lọc Chi nhánh/Nguồn/Nhân viên/Trạng thái phía trên** (giống mục 1 và 3), chỉ trừ checkbox ẩn dữ liệu test.
3. **Lead theo tuần theo Model — từng Chi nhánh (6 tuần gần nhất)** — mỗi chi nhánh 1 biểu đồ cột chồng (stacked bar) riêng, xếp cạnh nhau trong `#weeklyChartsGrid` (CSS grid `auto-fit`, tự xuống dòng khi màn hẹp). Tự vẽ bằng SVG thuần (không dùng thư viện chart), tính theo **Ngày tạo**, tuần từ Thứ 2 đến Chủ nhật (`startOfWeekTs()`). Model hiển thị tối đa 7 màu riêng (`MODEL_COLORS`, cycle nếu >8 model) + gộp phần dư vào "Khác"; lead thiếu Model tính vào nhóm "(Chưa nhập Model)" riêng (không gộp vào "Khác"); màu Model tính chung trên toàn bộ dữ liệu (không tính riêng theo từng chi nhánh) để đồng nhất màu giữa các chi nhánh; trục cao dùng **chung 1 thang đo `maxTotal`** giữa tất cả chi nhánh để so sánh công bằng (chi nhánh ít lead hơn thì cột thấp hơn thật, không bị co giãn riêng theo max của chính nó). Danh sách chi nhánh theo thứ tự cố định `BRANCH_ORDER = ['NT','ĐL','PY','PR','BL']`, chỉ hiện chi nhánh nào có dữ liệu; lead chưa gán chi nhánh không được vẽ riêng ở mục này (đã có mục 9 theo dõi thiếu dữ liệu). **Mục này, mục 1 (Phễu) và mục 2 (Trạng thái) CỐ Ý không áp dụng bộ lọc Chi nhánh/Nguồn/Nhân viên/Trạng thái phía trên** — luôn tính trên toàn bộ dữ liệu (chỉ trừ checkbox ẩn dữ liệu test) để không bị mất chi nhánh/bước nào khi đang lọc riêng 1 chi nhánh.
4. **Khách Hot & Very Hot cần theo dõi** — bảng riêng, LUÔN hiện (không phải toàn bộ lead — bảng tổng đã xem được trên app CRM nên cố ý không lặp lại ở đây, quyết định có chủ đích 09/2026). Very Hot luôn xếp trên Hot (`trangThaiPriority()`); **trong cùng nhóm, khách lâu chưa cập nhật nhất lên đầu** (đổi 27/10/2026, trước đó mới cập nhật lên trước). Cột "Chưa cập nhật" (số ngày, `daysSince()`): nhãn vàng từ 7 ngày, đỏ từ 14 ngày; tiêu đề ghi số khách quá 14 ngày. Nhãn trạng thái trung tính (bỏ nền đỏ dòng Veryhot), màu đỏ/vàng dành cho quá hạn. Ngày cập nhật hiện `dd/mm/yyyy HH:mm`. Cột SĐT dùng `maskPhone()` **ẩn 3 ký tự cuối** (thêm 09/2026, dữ liệu nhạy cảm nhiều người xem chung báo cáo) — mask theo `sdtHienThi` (chuỗi gốc để hiển thị), không phải khoá dedup `sdt`.
5. Lead theo Nhóm nguồn.
6. Lead theo Chi nhánh.
7. Model quan tâm nhiều nhất.
8. Lead theo Nhân viên phụ trách (hiển thị `nhanVienTen`, fallback email nếu chưa có trong roster). Từ 27/10/2026 tách nguồn: Lead công ty (nhóm nguồn trong `NGUON_CONG_TY` = Facebook, Website, TikTok) · Nguồn khác (nhóm "Khác": TVBH, Hotline, HTV…) · Chưa ghi nguồn · % lead công ty (nhãn vàng khi ≥ 80% và ≥ 10 lead: TVBH gần như chỉ nhập lead công ty chia về). Xếp theo chi nhánh `BRANCH_ORDER` (`theoThuTuCN()`).
9. **Dữ liệu thiếu — giai đoạn triển khai**: bảng Chi nhánh × Nhân viên, đếm lead thiếu Tiến trình (`tienTrinhMaxNum===0`), thiếu Model, thiếu Nguồn (`!nhomNguon`, thêm 27/10/2026); "% lead thiếu" nhãn đỏ khi ≥ 50% (28/10/2026, ngưỡng 30% làm gần như dòng nào cũng đỏ); xếp theo chi nhánh, dùng cho GĐBH từng chi nhánh chấn chỉnh nhân viên trong giai đoạn mới triển khai CRM (09/2026). **Chỉ mang tính tạm thời** — cân nhắc bỏ mục này khi dữ liệu nhập đã ổn định, tránh biến thành báo cáo "trị" nhân viên lâu dài ngoài ý định ban đầu.

"Đã ký hợp đồng" (`isWon()`) nhận diện bằng cách tìm chuỗi "ký hợp đồng" (không dấu) trong `tienTrinhMaxLabel` — không hardcode đúng số bước 6, để vẫn đúng nếu công ty đổi thứ tự bước trong CRM. "Đã dừng/không mua" (`isLost()`) = `tienTrinhMaxNum >= 7`.

Bảng "Danh sách chi tiết lead" (hiện toàn bộ) đã **bỏ hẳn** khỏi trang (từng có ở bản đầu, xem lịch sử git nếu cần) theo yêu cầu người dùng — lý do: quá nhiều dòng, và xem được đầy đủ trên ứng dụng CRM gốc rồi.

## Tab CRM trong `index.html`

Tab 8 "CRM 🔒" — **tạm ẩn bớt từ 09/2026, mở lại cho Bán hàng thường và PGĐ từ 09/2026**: hiện Admin, nhóm `mkt`/`marketing`, `ban hang` và `pgd`/`pho giam doc` xem được (`_classifyGroup()`, nhánh này phải đặt **trước** nhánh `gd` chung vì "pgd" bỏ dấu vẫn chứa substring "gd"); **GĐ thường (`gd`/`giam doc`) được mở từ 28/09/2026** — giờ mọi nhóm GĐ/PGĐ/Bán hàng/MKT + Admin đều xem được. Lazy-load iframe khi bấm vào tab lần đầu, giống cơ chế các tab MKT/Chính sách/Quy định.

## Trigger

`crmSync`: **1 trigger duy nhất `everyMinutes(30)`** (24/7) — dùng hàm có sẵn `setupCrmSyncTrigger()`/`removeCrmSyncTrigger()`, không tự viết `ScriptApp.newTrigger()` tay. Nhắc kiểm tra trang ⏰ Triggers trước khi cài (hạn mức ~20 trigger/project tính chung với các file `.gs` khác).

## ⚠️ Bẫy đã gặp: dò cột header phải bỏ dấu trước khi so khớp

Lần đầu chạy `crmSync()` trả về **0 khách hàng** dù Sheet có đủ dữ liệu thật (đã verify bằng hàm debug tạm: đúng tab, đúng 82 hàng, đúng cấu trúc cột). Nguyên nhân: `detectCrmColumns_()` ban đầu so khớp **trực tiếp chuỗi có dấu** (`h === "số điện thoại"`), và riêng cột này không khớp được (dù hiển thị giống hệt bằng mắt) — khả năng cao do lệch encoding Unicode dấu tiếng Việt (NFC/NFD) giữa dữ liệu Bizfly xuất ra Sheet và chuỗi hardcode trong code, dù các cột có dấu khác (Chi nhánh, Nhân viên, Nguồn...) vẫn khớp bình thường. Hệ quả: cột "sdt" không được nhận diện → mọi dòng bị bỏ qua ở bước `if (!sdtKey) continue`.

**Đã sửa**: `detectCrmHeaderRow_()`/`detectCrmColumns_()` giờ so khớp qua `stripDiacritics_CRM_()` (bỏ dấu, hạ chữ thường) trước khi so sánh, thay vì so khớp chuỗi có dấu trực tiếp — tránh lặp lại lỗi tương tự dù nguyên nhân gốc (NFC/NFD) không rõ 100%. **Áp dụng nguyên tắc này cho mọi sync script đọc header tiếng Việt từ Sheet nguồn bên thứ 3 (không phải Sheet công ty tự tạo)** — độ tin cậy encoding thấp hơn Sheet nội bộ.

## Việc còn để ngỏ / có thể cần làm tiếp

- Dữ liệu CRM hiện còn rất ít (mới tích hợp từ đầu tháng 9/2026, lẫn nhiều dòng test) — số liệu báo cáo ban đầu sẽ không phản ánh đúng thực tế cho tới khi dữ liệu tích lũy đủ nhiều và đội ngũ ngừng dùng dữ liệu test trên Sheet thật.
