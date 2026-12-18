# Giao diện, tab và phân quyền (`index.html` và các trang module)

Chuyển nguyên văn từ `CLAUDE.md` ngày 15/10/2026. Đọc khi sửa tab/sub-tab, style dùng chung giữa các trang module, hoặc quyền xem.

## Bảng file HTML (đầy đủ)

| File | Vai trò | Auth | Chi tiết |
|---|---|---|---|
| `index.html` | Trang chính, desktop. 9 tab: 1.Hàng hóa · 2.BC Bán hàng (2.1 Báo cáo bán hàng, 2.2 CRM — CRM tab 7 riêng đến 18/12/2026) · 3.BC Dịch vụ · 4.HCNS (4.1 Nhân sự, 4.2 Chấm công; khoá cả tab) · 5.MKT (3 sub-tab, thêm 09/2026; 5.3 KM đối thủ thêm 30/10/2026, **đổi tên từ "MKT Thương hiệu" 09/2026**) · 6.Tra cứu văn bản (mở tự do: 6.1 Chính sách HTV, 6.2 Quy định nội bộ, 6.3 Nhà cung cấp CSVC; gom 18/12/2026) · 7.BC tuần (thêm 25/09/2026) · 8.KQKD (thêm 26/10/2026, Admin, TGĐ, KTT, PGĐ, GĐ) + tab Admin | Từng tab khoá riêng theo mật khẩu + nhóm quyền (xem bên dưới); tab 1, tab 6 và Admin không khoá | Tab Hàng hóa → [docs/module-hanghoa.md](docs/module-hanghoa.md) |
| `mobile.html` | Bản rút gọn cho di động, KCK_DATA/KCK_DATE trùng với index.html — **sửa 1 nơi thì nhớ sửa nơi kia**. Không có tab 4 (HCNS) lẫn tab 5 (MKT/FB Ads) | — | — |
| `chamcong.html` | Báo cáo chấm công chi tiết, nhúng iframe trong sub-tab "4.2. Chấm công" của tab 4 | Không tự có auth — được `index.html` gác cổng trước khi load iframe | [docs/module-chamcong.md](docs/module-chamcong.md) |
| `nhansu.html` | Báo cáo nhân sự chi tiết, nhúng iframe trong sub-tab "4.1. Báo cáo Nhân sự" của tab 4 | Không tự có auth (như trên) | [docs/module-nhansu.md](docs/module-nhansu.md) |
| `nhacungcap.html` | Danh bạ đầu mối Nhà cung cấp sửa chữa/bảo trì CSVC, nhúng iframe trong sub-tab "6.3. Nhà cung cấp CSVC" của tab 6 (chuyển từ tab 4 sang 18/12/2026) | **Không khoá** — tab 6 mở tự do | [docs/module-nhacungcap.md](docs/module-nhacungcap.md) |
| `mkt.html` | Báo cáo tổng hợp Bài viết thương hiệu (Nhật ký đăng bài Fanpage), nhúng iframe trong sub-tab "5.2. Bài viết thương hiệu" của tab 5 | Không tự có auth (như trên) | [docs/module-mkt.md](docs/module-mkt.md) |
| `fbads.html` | Dashboard Quảng cáo Facebook (chi phí, kết quả Messenger, cảnh báo chiến dịch kém hiệu quả), nhúng iframe trong sub-tab "5.1. Quảng cáo Facebook" của tab 5 (thêm 09/2026, **mặc định mở khi vào tab từ 09/2026**) | Không tự có auth (như trên) — dùng chung quyền với sub 5.2, khoá ở cấp tab 5 | [docs/module-fbads.md](docs/module-fbads.md) |
| `km_doi_thu.html` | Khuyến mãi đối thủ Khánh Hòa cho 4 model chủ lực, giá lăn bánh tạm tính, nhúng iframe trong sub-tab "5.3. KM đối thủ" của tab 5 (thêm 30/10/2026) | Không tự có auth — dùng chung quyền tab 5 | [docs/module-kmdoithu.md](docs/module-kmdoithu.md) |
| `theo_doi_chinh_sach.html` | Tra cứu chính sách HTV theo hiệu lực áp dụng, nhúng iframe trong sub-tab "6.1. Chính sách HTV" của tab 6 | **Không khoá** — mở cho mọi nhóm kể cả chưa đăng nhập | [docs/module-chinhsach.md](docs/module-chinhsach.md) |
| `quy_dinh_noi_bo.html` | Tra cứu quy định/quy chế nội bộ (file Word gốc trên Drive + tóm tắt), nhúng iframe trong sub-tab "6.2. Quy định nội bộ" của tab 6 (tab 7 riêng → sub-tab 4.4 HCNS 09/2026 → tab 6 từ 18/12/2026) | **Không khoá** — tab 6 mở tự do | [docs/module-quydinh.md](docs/module-quydinh.md) |
| `crm.html` | Báo cáo tổng hợp CRM (phễu chuyển đổi lead, nguồn, chi nhánh, nhân viên — dữ liệu từ CRM Bizfly), nhúng iframe trong sub-tab "2.2. CRM" của tab 2 (panel riêng `tab-crm`, nút tab 2 được tô khi mở; thanh 2.1/2.2 chỉ hiện với quyền `crm`, KTT không thấy) | Không tự có auth (như trên) — dùng chung quyền với tab Bán hàng | [docs/module-crm.md](docs/module-crm.md) |
| `baocaotuan.html` | Báo cáo tuần chi nhánh (quá trình điều hành của GĐCN gửi TGĐ: đề xuất cần quyết, trọng tâm tuần, cải tiến, TCT giao, cảnh báo quá hạn/chưa cập nhật), nhúng iframe trong tab 7 (thêm 25/09/2026; tab 8 đến 18/12/2026). Dữ liệu `baocaotuan.json` — **giai đoạn đầu chuyển tay từ Excel** bằng `Bao cao tuan/xlsx_to_json.ps1`, sau này Google Sheet + Apps Script ghi cùng cấu trúc | Không tự có auth (như trên) — khoá cấp tab key `bct`: **mọi tài khoản đã đăng nhập** (mở cho tất cả 19/10/2026; trước đó Admin + GĐ). Chưa đăng nhập: nút tab ẩn | [docs/module-baocaotuan.md](docs/module-baocaotuan.md) |
| `loinhuan.html` | Bản đồ lợi nhuận gộp từng xe 2026 (mỗi xe một ô vuông tô màu; 2 tab con: theo xe báo bán để rà hỗ trợ HTV, theo xe ký để dự kiến lợi nhuận), mở từ ô KPI "Lợi nhuận gộp" cạnh ô Bảo Lộc ở tab 2 BC Bán hàng, trong cửa sổ nổi `#ln-modal` (thêm 23/10/2026; ban đầu là tab 9 riêng, rồi thẻ 12, cùng ngày chuyển thành ô KPI). Dữ liệu `loinhuan.json` (tạo tay, không tự đồng bộ) | Không tự có auth — `index.html` gác cổng bằng quyền `ln` (chỉ Admin, GĐ/PGĐ, Bán hàng; **MKT không xem**) | [docs/module-loinhuan.md](docs/module-loinhuan.md) |
| `kqkd.html` | Đánh giá KQKD chi nhánh theo tháng (tổng quan, phòng kinh doanh, xưởng dịch vụ, lưu ý, cách tính), nhúng iframe trong tab 8 (thêm 26/10/2026; tab 9 đến 18/12/2026, thay thẻ link trang claude.ai trong tab Admin). Giao diện + số liệu nằm trong `kqkd.enc.json` **đã mã hóa** | Hai lớp: `index.html` chỉ hiện tab với quyền `kqkd` (Admin, TGĐ, KTT, PGĐ, GĐ); trang tự đòi **mật khẩu KQKD** để giải mã | [docs/module-kqkd.md](docs/module-kqkd.md) |
| `chiso_dv.html` | Radar chỉ số Dịch vụ, nhúng iframe trong sub-tab "3.2. Radar chỉ số" của tab 3 (18/12/2026) | Không tự có auth — dùng chung quyền tab 3 | [docs/module-chisodv.md](module-chisodv.md) |
| `palisade.html` | Palisade LX3 theo dõi riêng, mở từ tab con "Palisade LX3" trong mục "2. Giả định đặt hàng" của tab 1 | Không tự có auth — theo quyền xem Giả định đặt hàng | [docs/module-hanghoa.md](module-hanghoa.md) |
| `tac_vu.html` | Tình trạng tác vụ hẹn giờ trên máy phụ (dữ liệu `tac_vu.json` ở nhánh `trang-thai`, do `dashboard/giam_sat_tac_vu.py` Project A ghi). Link từ thẻ "Bot và hệ thống agent" ở tab Admin (18/12/2026) | Không khoá (chỉ có tên tác vụ, giờ chạy, kết quả) | — |

## Tab 4 (HCNS), tab 5 (MKT), tab 6 (Tra cứu văn bản) và lazy-load

Sub-tab dùng `.subtabs`/`.subtab`/`.subtab-panel` trong `index.html` (khác `.tabs`/`.tab` cấp cao nhất), đánh số trong nhãn (4.1, 4.2…), mỗi sub-tab lazy-load iframe riêng khi mở lần đầu.

**Tab 4 "HCNS"** (key `ns`): 4.1 Báo cáo Nhân sự, 4.2 Chấm công, hàm `switchNsSub('ns'|'cc')`. Từ 18/12/2026 **khoá cả tab** như các tab khác (`switchTab('ns')` hỏi mật khẩu, quyền `ns`). Trước đó tab 4 còn 2 sub-tab mở tự do (Nhà cung cấp CSVC, Quy định nội bộ) nên phải khoá từng sub-tab với tham số `silent`; cơ chế này đã bỏ.

**Tab 6 "Tra cứu văn bản"** (key `policy`, giữ key cũ; thêm 18/12/2026 theo phản biện kiến trúc trang, anh Khanh duyệt): **mở tự do**, 3 sub-tab 6.1 Chính sách HTV (`cs`, `theo_doi_chinh_sach.html`), 6.2 Quy định nội bộ (`noiquy`, `quy_dinh_noi_bo.html`), 6.3 Nhà cung cấp CSVC (`ncc`, `nhacungcap.html`); hàm `switchVbSub()`, bảng trang `_VB_TRANG`. Badge "Mới" (chính sách HTV cập nhật trong 3 ngày) vẫn gắn trên nút tab 6.

**Tab 5 "MKT" có 3 sub-tab** (5.3 "KM đối thủ" — `km_doi_thu.html`, key `kmdt` — thêm 30/10/2026, cùng cơ chế và cùng quyền với 2 sub-tab dưới đây) (thêm 09/2026, cơ chế tương tự tab 4 nhưng đơn giản hơn — **không khoá riêng từng sub**; tab tự đổi tên từ "MKT Thương hiệu" → "MKT" và đảo thứ tự 2 sub-tab 09/2026): "5.1. Quảng cáo Facebook" (`fbads.html`, **mặc định mở khi vào tab** từ 09/2026) và "5.2. Bài viết thương hiệu" (`mkt.html`, tên hiển thị cũ "Nhật ký đăng bài" — nội bộ vẫn dùng key `mkt`), chuyển qua hàm `switchMktSub('mkt'|'fbads')`, mỗi sub lazy-load iframe riêng khi mở lần đầu. Khác tab 4: cả 2 sub dùng chung đúng 1 quyền xem tab `mkt` — `switchTab('mkt')` vẫn khoá ở **cấp tab** như cũ (không đẩy việc kiểm tra quyền xuống từng sub như tab 4), nên `switchMktSub()` không cần tham số `silent`/kiểm tra quyền riêng.

Các trang nhúng iframe (`chamcong/nhansu/nhacungcap/mkt/fbads/theo_doi_chinh_sach/quy_dinh_noi_bo/crm.html`) đều **lazy-load** — chỉ set `iframe.src` khi người dùng thực sự bấm vào tab/sub-tab đó lần đầu (xem `_doSwitchTab()`/`switchNsSub()` trong `index.html`), tránh tải dữ liệu thừa.

## Link mở thẳng tab

Thêm 18/12/2026 (anh Khanh). Địa chỉ `index.html` luôn mang tab đang xem: `_ghiHashTab()` ghi `#<tab>` hoặc `#<tab>-<sub>` bằng `history.replaceState` mỗi khi đổi tab hay sub-tab. Tab 1 không có `#`. Chép thanh địa chỉ gửi đi thì người nhận mở đúng tab; tải lại trang vẫn giữ tab đang xem.

`_moTabTheoHash()` chạy khi tải trang (`setTimeout` sau `_restoreAuthSession()`) và khi `hashchange`. Nó đi qua `switchTab()`, nên tab khoá vẫn hỏi mật khẩu trước, sau khi đăng nhập thì mở đúng tab và sub-tab. `#admin` bị bỏ qua nếu không phải Admin.

| STT | Khoá | Mở |
|---|---|---|
| 1 | `#bh` | 2. BC Bán hàng |
| 2 | `#dv-dvth`, `#dv-dvrd`, `#dv-dvlt`, `#dv-dvls`, `#dv-dvpbi` | 3.1 Tổng hợp, 3.2 Radar chỉ số, 3.3 Tiếp nhận, 3.4 Công việc cần làm sớm, 3.5 Power BI cũ (link cũ `#pbi` tự chuyển sang đây) |
| 3 | `#ns-ns`, `#ns-cc` | 4.1 Nhân sự, 4.2 Chấm công |
| 4 | `#mkt-fbads`, `#mkt-mkt`, `#mkt-kmdt` | 5.1 Quảng cáo FB, 5.2 Bài viết, 5.3 KM đối thủ |
| 5 | `#policy-cs`, `#policy-noiquy`, `#policy-ncc` | 6.1 Chính sách HTV, 6.2 Quy định nội bộ, 6.3 Nhà cung cấp CSVC (link cũ `#ns-ncc`, `#ns-noiquy` tự chuyển sang đây) |
| 6 | `#crm`, `#bct`, `#kqkd`, `#admin` | 2.2 CRM, tab 7–8, Admin |

Thêm tab hoặc sub-tab mới: thêm khoá vào `_TAB_KEYS` / `_SUB_KEYS`, gọi `_ghiHashTab()` cuối hàm chuyển sub-tab, cập nhật bảng này.

## Quy ước giao diện chung giữa các trang module

**Tab dạng dashboard (1, 2.1, 3.2, 4.1, 5.1, 5.2; người dùng chốt 18/12/2026):** theo 6 chuẩn tối thiểu ở `G:\My Drive\1. Project A\Kien truc agent\giao-dien-2-dieu-hanh\QUY_CHUAN.md` mục 4 (dòng trạng thái, câu nhận định, hàng số chỉ tiêu, không tràn ngang, trạng thái tải, bộ lọc).

**Tab 4–8 và 2.2 CRM theo "Giao diện 1 – tinh tế" (người dùng chốt 21/11/2026), chỉ dùng trên máy tính:** 9 trang module của tab 4–6 và 2.2 (nhansu, chamcong, nhacungcap, quy_dinh_noi_bo, mkt, fbads, km_doi_thu, theo_doi_chinh_sach, crm) nạp thêm `giao-dien-1.css` **ngay trước `</head>`** (sau `<style>` riêng, để ghi đè): font Inter, nội dung 400 và chỉ 500 cho tiêu đề/đầu bảng/số KPI/chữ được nhấn (kể cả `font-weight` 600–800 viết trong JS), không in hoa, màu nhấn `#3b5bdb`, đầu bảng nền `#f7f8fa`, bo 8px. Thông số gốc: `G:\My Drive\1. Project A\Kien truc agent\giao-dien-1-tinh-te\QUY_CHUAN.md`. `baocaotuan` tự khai báo theo chuẩn này; `kqkd` chưa chuyển (giao diện trong file mã hóa). Trang module mới của tab 4–9: nạp cả `chung.css` và `giao-dien-1.css`. Không làm giao diện điện thoại cho các trang này. **Cột STT (người dùng chốt 22/11/2026, thay quyết định bỏ STT ngày 21/11):** mọi bảng danh sách có cột STT đầu tiên để gọi tên hạng mục; tab 4–9 tự thêm bằng CSS trong `giao-dien-1.css` (bảng có `<thead>`; số tự đánh lại khi sắp xếp/lọc; không đánh dòng có `colspan`, `.dong-tong`, `.row-total`, `.section-head`, `.budget-total`; bảng ma trận chỉ tiêu thêm `class="khong-stt"`; bảng có `<colgroup>` phải thêm `<col style="width:48px">` đầu tiên). Tab 1–3 và trang mới cũng phải có STT. Đợt 2 (21/11/2026, người dùng duyệt): bỏ ô "Hôm nay", bỏ biểu tượng cảm xúc, ô trống ghi "–"; trang mới cũng theo các điều này. Bề ngang tối đa tab 4–9 thống nhất 1280px (`.wrap` trong `giao-dien-1.css`, bằng BC tuần và KQKD; người dùng chốt 21/11/2026), tab 1–3 giữ 1600px. Tab 1–3 (`index.html`, `loinhuan`, `palisade`) **không** nạp `giao-dien-1.css`.

**Chuẩn tab 1–3 (người dùng chốt 27/10/2026): theo phong cách tab Hàng hóa / Bán hàng của `index.html`, đặt trong file dùng chung `chung.css`.**
- Trang module thêm `<link rel="stylesheet" href="chung.css">`, trong `<style>` riêng chỉ giữ phần đặc thù của trang. Giá trị chung sửa ở `chung.css`, không chép lại vào từng trang.
- Font Be Vietnam Pro (số KPI: JetBrains Mono); nền `#f0f4fa`; chữ phụ `--muted #5E6E8A` (28/10/2026, áp cả index; `#6b7a9e` cũ chỉ đạt 4,28:1); khung `.panel` trắng viền `#dce3f0` bo 12px; tiêu đề mục 13px/600 màu `--accent #2563eb`, đánh số dạng "2. Tiêu đề" (thẻ `<span class="chart-num">` cũ tự hiển thị thành "2."); bảng 13px, đầu bảng nền `--blue #1a4fa0` chữ trắng 12px (bảng phụ, bảng trong tooltip, bảng lưới đặc thù: thêm `class="bang-nhe"` để đầu bảng không nền xanh); cột số `class="num"` (căn phải); nhãn `.badge` + `.xau` / `.canh` / `.tot` (màu đỏ / vàng / xanh lá như index), chỉ tô khi vượt ngưỡng; KPI `.kpi` + `.xau/.canh/.tot` tô màu số; hàng KPI mặc định 5 ô, `.kpi-row.c3/.c4/.c6` cho 3/4/6 ô.
- Lớp khác trong `chung.css` (28/10/2026): `.tag` nhãn phân loại trung tính (nhóm, phòng ban, khối — không tô màu tốt/xấu); `.t-xau/.t-canh/.t-tot` màu chữ trạng thái; tên nhãn cũ `.badge.bad/late`, `.warn/pending`, `.good/done` đã có sẵn màu tương ứng, không cần đổi tên trong mã khi chuyển trang.
- Khi chuyển một trang: xoá định nghĩa `.chart-num` tròn cũ cùng lúc (nếu không sẽ thành "1." trong vòng tròn); số 0 trong bảng hiện "0" nhạt, không để ô trống.
- `chung.css` có biến tên cũ (`--navy`, `--ink`, `--ink-soft`, `--line`, `--panel`) trỏ về màu mới, để trang chưa chuyển hết vẫn hiển thị gần đúng.
- **Đã chuyển hết (28/10/2026):** crm, nhacungcap, mkt, fbads, chamcong, nhansu, theo_doi_chinh_sach, quy_dinh_noi_bo dùng `chung.css`. **Không dùng `chung.css`, chỉ đồng bộ font và biến màu** (người dùng chốt 28/10/2026): baocaotuan (từ 01/11/2026 theo chuẩn riêng "Giao diện 1 – tinh tế": font Inter, màu trung tính, không đồng bộ biến màu với `chung.css`; xem `docs/module-baocaotuan.md`), loinhuan (lưới ô màu + đầu bảng dính 3 tầng sẽ vỡ theo kiểu bảng chung), kqkd (giao diện nằm trong file mã hóa; chỉ khung mật khẩu đổi màu nhấn). Trang module mới: dùng `chung.css` ngay từ đầu. Tab Hàng hóa (`index.html`): tiêu đề mục `.sec-title` đổi theo kiểu `.card-title` tab Bán hàng (chữ thường 13px, màu `--accent`, bỏ màu riêng từng nhóm và emoji; dòng cảnh báo dùng `.sec-title.canh-bao` màu vàng đậm) — 28/10/2026, người dùng duyệt; muốn trả lại kiểu cũ thì xem commit "Tab Hàng hóa: tiêu đề mục…". Mục "Quy ước cũ" bên dưới chỉ còn là lịch sử.
- Biến bổ sung trong `chung.css`: `--cam` (cam cho thanh/cột — `--accent` giờ là xanh), `--gold`, `--accent-text` (chữ cam nhỏ); tên KPI cũ `.kpi.green/.red/.gold` đã có màu tương ứng. KPI chỉ tô màu số khi bất thường (vd trễ hạn > 0), không tô cố định.

Quy ước cũ (Inter, navy `#1B4F8C`, `.chart-num` tròn), áp dụng cho trang chưa chuyển:

(Lịch sử, trước `chung.css`) `chamcong.html`, `nhansu.html`, `mkt.html`, `fbads.html`, `theo_doi_chinh_sach.html`, `quy_dinh_noi_bo.html`, `crm.html` là 7 trang độc lập (nhúng iframe riêng trong `index.html`), **không dùng chung 1 file CSS** — mỗi file tự khai báo style riêng, nên rất dễ bị lệch nhau khi sửa từng file một cách rời rạc (từng xảy ra nhiều lần: header nhỏ hơn/màu khác, `.wrap` rộng khác nhau, số thứ tự mục 2 kiểu khác nhau, màu hover bảng lệch hex — đã rà soát và đồng bộ 09/2026). Khi sửa hoặc thêm style dùng chung giữa các trang này, nhân bản đúng theo chuẩn hiện có thay vì tự chọn giá trị mới:
- Màu tiêu đề: `--navy:#1B4F8C` (khai báo trong `:root` của từng file — nếu file chưa có biến này, thêm vào thay vì hardcode hex lặp lại).
- Tiêu đề `<h1>` đầu trang: cỡ chữ `24px`, `font-weight:800` khi CÓ dùng — nhưng **từ 09/2026, không trang module nào (nhúng iframe) còn `<h1>` nữa**, kể cả trang nhúng thẳng ở tab cấp cao nhất chứ không riêng sub-tab (đổi 09/2026, theo yêu cầu người dùng — ban đầu chỉ bỏ ở 6 sub-tab của tab 4/5 vì trùng nhãn sub-tab, sau đó người dùng yêu cầu bỏ nốt ở `theo_doi_chinh_sach.html`/tab 6 và `crm.html`/tab 7 dù 2 trang này không phải sub-tab — vậy nên coi đây là quy ước áp dụng cho **toàn bộ 8 trang module**, không còn ngoại lệ theo sub-tab/tab nữa). Áp dụng luôn cho module mới thêm sau này — **trang module mới không cần `<h1>` ngay từ đầu**, không cần đợi được yêu cầu bỏ riêng. Các phần tử khác trong header (dòng "Cập nhật lúc...", mô tả ngắn dạng `<p>`, nút hành động như "Xem tất cả bài đăng Facebook", tag ngày/giờ) **vẫn giữ nguyên**, chỉ bỏ đúng `<h1>`. Quy tắc `24px`/`font-weight:800` ở trên giờ chỉ còn ý nghĩa lịch sử/tham khảo nếu sau này có lý do phải thêm lại `<h1>` ở 1 trang cụ thể.
- **Thiết bị:** toàn bộ link BH dùng trên máy tính (người dùng chốt 24/10/2026): tối ưu cho màn hình 1440–1920px, không sửa bố cục điện thoại.
- Container chính `.wrap`: `max-width:1280px` (quy ước cũ; trang dùng `chung.css` 1600px; tab 4–8 (trang nạp `giao-dien-1.css`, `baocaotuan`, `kqkd`) **1280px**, chốt 21/11/2026).
- Màu hover cho dòng bảng (`tr:hover`): `#F7F9FC`.
- **Màu chữ phụ** (27/10/2026): `--ink-soft:#5E6E8A` (đủ tương phản trên nền trắng; `#7385A0` cũ quá nhạt). Chữ cam cỡ nhỏ dùng `--accent-text:#B4531F`; `--accent:#E0793C` chỉ cho cột, thanh, viền.
- **Bộ màu nhãn (badge) chung** (27/10/2026), tên class mỗi trang giữ nguyên, chỉ thống nhất màu (nền / chữ): xấu, trễ `#FBE4DD` / `#B03A2E` · cảnh báo `#FBF1DC` / `#7A5F17` · tốt `#E2EFE4` / `#3B6B4B` · trung tính `#EEF3F9` / `var(--ink-soft)`. Chỉ tô nhãn khi thật sự cần chú ý (vượt ngưỡng), không tô mọi giá trị > 0.
- **Tiêu đề mục** (`.panel h3`, `.panel summary`): 15px, đậm 700, chữ thường, màu `--navy`, không giãn chữ; không tô màu khác trong tiêu đề. Tiêu đề phụ bên trong panel: 13px.
- **Ngày** hiển thị `dd/mm/yyyy` (nhãn biểu đồ `dd/mm`), không dùng `toLocaleDateString` (ra "5/10/2026").
- **Màu chi nhánh** khi vẽ theo chi nhánh: theo `index.html` (`--nt #4a90d9`, `--pr #d4ac0d`, `--py #82c9a0`, `--dl #d4693a`, `--bl #7e5ea8`).
- Font: `'Inter', sans-serif` cho toàn bộ trang, kể cả bảng/mô tả — không để fallback stack (`-apple-system`...) đứng trước Inter, sẽ khiến chữ hiển thị bằng font hệ điều hành thay vì Inter.
- **Đánh số mục/panel**: dùng badge tròn `<span class="chart-num">N</span>` (nền `--navy`, chữ trắng, tròn 20px) đặt trước tiêu đề trong `<h3>`/`<summary>` — không dùng kiểu số thường `"3. Tiêu đề"`. CSS class `.chart-num` cần khai báo riêng trong từng file (copy nguyên khối từ 1 trong 4 file trên).
- **Panel nào luôn hiện, panel nào thu gọn** (anh Khanh chốt lại 28/10/2026, thay quy tắc "1–2 mục luôn hiện"): phần tổng quan (hàng KPI, so sánh chi nhánh), bất thường và xu hướng **luôn hiện** (`<div class="panel">`), xếp theo thứ tự KPI → so sánh → bất thường/xu hướng → chi tiết như tab Bán hàng; danh sách dài, phân tích chuyên sâu, chẩn đoán dữ liệu và thiết lập **thu gọn** (`<details class="panel"><summary>...`). Mỗi chủ đề chỉ ở một chỗ; không dùng lớp "Chuyên đề"/đường kẻ chia phần, khối con trong mục thu gọn dùng `.sub-title`. Panel có logic tự ẩn khi rỗng (`style.display='none'` khi không có dữ liệu, ví dụ các mục cảnh báo trong `chamcong.html`) không tính vào quy tắc này.

## Hệ thống phân quyền (`index.html`)

- Nguồn: cột "Nhóm" trong Sheet Users, nhận diện theo **từ khoá chứa trong chuỗi** (không cần khớp tuyệt đối, không phân biệt hoa/thường/dấu — xem `_stripDiacritics()`), hoặc cờ `isAdmin=TRUE`.
- Bảng quyền (hàm `_classifyGroup()`):

  | Nhóm (chứa từ khoá) | Xem được tab |
  |---|---|
  | Admin (`isAdmin=TRUE`) | Tất cả (Bán hàng, Dịch vụ, HCNS, MKT, CRM, BC tuần, KQKD) |
  | `tgd` hoặc `tong giam doc` (Tổng Giám đốc, thêm 26/10/2026 — **phải xét trước** `pgd`/`gd` vì đều chứa "gd"/"giam doc") | Như Admin trừ tab Admin: Bán hàng, Dịch vụ, HCNS, MKT, CRM, BC tuần, **KQKD** |
  | `ktt` hoặc `ke toan truong` (Kế toán trưởng, thêm 23/11/2026) | Bán hàng (kèm ô Lợi nhuận gộp), BC tuần, **KQKD** |
  | `pgd` hoặc `pho giam doc` (Phó Giám Đốc, khớp cả viết tắt lẫn viết đầy đủ — **phải xét trước** `gd` bên dưới vì "pgd" cũng chứa substring "gd") | Bán hàng, Dịch vụ, HCNS, MKT, CRM, BC tuần, **KQKD** (23/11/2026) |
  | `gd` / `giam doc` (Giám Đốc thường) | Bán hàng, Dịch vụ, HCNS, MKT, CRM (mở 28/09/2026), BC tuần (mở 28/09/2026), **KQKD** (23/11/2026) |
  | `hcns` / `nhan su` | HCNS, BC tuần |
  | `mkt` / `marketing` | Bán hàng, MKT, CRM, BC tuần |
  | `ban hang` (không khớp `mkt`/`marketing`) | Bán hàng, MKT, CRM, BC tuần |
  | `dich vu` | Dịch vụ, BC tuần |
  | Không khớp gì (Văn phòng, Kế toán…) | Chỉ BC tuần |

  **BC tuần mở cho mọi tài khoản đã đăng nhập từ 19/10/2026** (trưởng BP cùng xem để họp giao ban).

  **Ô KPI "Lợi nhuận gộp" cạnh Bảo Lộc trong tab 2 (`ln`, thêm 23/10/2026, anh Khanh): chỉ Admin, GĐ/PGĐ (gồm Tổng GĐ) và Bán hàng thường.** Ô `#kpi-ln` chỉ được chèn khi có `ln` (`_lnKpiHTML()`, gọi trong `renderKPI()` và `updateKpiCards()`, vì hai hàm này dựng lại cả hàng KPI); nhóm MKT/Marketing vẫn vào được tab 2 nhưng không thấy ô này (nhánh `mkt` được xét trước nhánh `ban hang`, nhóm ghi cả "MKT - Bán hàng" cũng rơi vào nhánh `mkt`). Vì là khoá client-side nên file `loinhuan.json` (giá vốn, lợi nhuận, tên khách từng xe) vẫn tải được bằng đường dẫn trực tiếp trên GitHub Pages — anh Khanh biết và chấp nhận (23/10/2026).

  **CRM tạm ẩn bớt từ 09/2026, mở lại cho Bán hàng thường và PGĐ từ 09/2026, mở nốt cho GĐ thường 28/09/2026** — hiện Admin/PGĐ/GĐ/MKT/Bán hàng thường đều xem được CRM.

  Từ 09/2026, Chấm công không còn là quyền riêng — ai xem được tab Nhân sự thì xem được luôn sub-tab Chấm công bên trong (xem giải thích ở bảng File HTML phía trên).

- **Bảng phân quyền hiển thị ở đầu tab Admin** (`_permMatrixHTML()` trong `index.html`, thêm 26/09/2026) — tự tính từ `_classifyGroup()` với tên nhóm mẫu, sửa quyền là bảng tự đúng; chỉ cần sửa hàm này khi **thêm nhóm hoặc tab mới** (thêm dòng/cột).
- **Tab 8 "KQKD"** (quyền `kqkd`, 26/10/2026): khoá ẩn tab như các tab khác, nhưng số liệu thì **bảo mật thật** bằng mã hóa (`docs/module-kqkd.md`). Thẻ link trang claude.ai trong tab Admin (25/10/2026) đã bỏ.
- **Tab 3 "BC Dịch vụ"** (28/11/2026, anh Khanh): tab 3 nhúng mục Tổng hợp của trang tra cứu GTGT (`https://tinthanhgroup.github.io/tra-cuu-kh/?nhung=tonghop`, project `19. Tu van GTGT`): đăng nhập bằng tài khoản tra cứu (dùng chung phiên vì cùng địa chỉ), mỗi tài khoản thấy chi nhánh như trên trang tra cứu; số liệu đi qua Apps Script tra cứu, không nằm trong repo này. Từ 18/12/2026 tab 3 có 5 sub-tab: **3.1. Tổng hợp** (trang GTGT trên), **3.2. Radar chỉ số** (`chiso_dv.html`, [docs/module-chisodv.md](module-chisodv.md)), **3.3. Tiếp nhận** và **3.4. Công việc cần làm sớm** (trang tra cứu `&muc=lt|ls`, mọi chi nhánh), chung quyền `dv`; **3.5. Power BI (cũ)** chỉ hiện với quyền `pbi` (Admin; nhóm Dịch vụ từ 15/12/2026). Power BI là tab 10 riêng từ 28/11/2026, gom vào tab 3 ngày 18/12/2026 (anh Khanh).
- **Thẻ "Bot và hệ thống agent" trên cùng tab Admin** (`_chiPhiBotHTML()`, thêm 25/10/2026, thêm nút thứ hai 27/10/2026): hai nút mở `http://localhost:8765/` (bảng điều khiển bot, chi phí) và `http://localhost:8765/he-thong` (sơ đồ, danh mục skill/subagent/trợ lý/quyền, tự sinh từ file); máy chủ do máy anh Khanh chạy (Project A `dashboard/trang_chi_phi.py`), chỉ mở được trên máy đó. **Chỉ ghi địa chỉ localhost trong repo công khai**: không ghi mã tài khoản thanh toán, mã project Google Cloud hay số liệu mức dùng.
- **Thẻ "Trang Artifact (claude.ai)" trong tab Admin** (`_artifactCard()`, thêm 26/11/2026): bảng tên, nội dung, ngày cập nhật các trang Artifact, đọc `artifact.json`. File này sinh từ `Artifact.md` ở gốc Project A bằng `dashboard/artifact_bh.py`, không sửa tay. Link chỉ mở được bằng tài khoản Claude của anh Khanh; repo công khai nên chỉ ghi tên và mô tả ngắn, không ghi email tài khoản.
- Đây là khoá **client-side** (ẩn hiển thị), KHÔNG phải bảo mật dữ liệu thật — dữ liệu vẫn tải hết về trình duyệt. Không tự ý nâng cấp thành "bảo mật thật" trừ khi được yêu cầu (đổi kiến trúc lớn).
- Mục "Xe chưa xuất HĐ" dùng cờ riêng `_isAdmin`/`_isGD`, **không dùng chung** điều kiện với quyền xem tab Nhân sự (2 thứ này từng bị gộp chung gây lộ dữ liệu ngoài ý muốn cho nhóm HCNS — đã tách hẳn, giữ nguyên tách biệt).
