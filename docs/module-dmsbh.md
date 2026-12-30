# Module Đối chiếu DMS bán hàng (`dms_bh.html`)

Thêm 28/12/2026 (anh Khanh). Từ 29/12/2026 là nút **"Đối chiếu DMS"** ở tab 1 Hàng hóa, sau "Chưa xuất HD" (anh Khanh; 28/12 là sub-tab 2.6 của tab 2, đã bỏ, link `#dms` không còn). Bấm nút thì `index.html` nhúng `dms_bh.html` bằng iframe trong vùng nội dung tab 1 (`typeFilter==='dms'` trong `renderHH()`); số trên nút = tổng dòng lệch nhóm `lech` (`window._dmsBH`, nạp trong `_loadAdminNghi()`). Quyền (`_canSeeDMS()`): Admin trang BH (cờ isAdmin), cấp giám đốc (nhóm chứa "gd"/"giam doc": TGĐ, PGĐ, GĐ, GĐBH — `_isGD`) và nhóm Bán hàng không kèm MKT (`_isNhomBH`: admin bán hàng chi nhánh). Từ 30/12/2026 thêm **KTT** (`_isKTT`, nhóm "ktt"/"ke toan truong") để theo dõi mục Thanh toán HTV: KTT không thuộc nhóm nào khác thì iframe mở thẳng `dms_bh.html?…&muc=thanh_toan` (trang đọc tham số `muc`). Người khác không thấy nút, `toggleType` cũng chặn. 28–29/12 chỉ Admin; mở rộng 29/12/2026 (anh Khanh). Nhóm Bán hàng trong Sheet Users là cấp quản lý (đã xem ô Lợi nhuận gộp), không gồm tư vấn bán hàng.

## Mục đích

Admin bán hàng vẫn nhập tay DATA TỔNG / ĐƠN HÀNG (đặt hàng, đổi màu, thanh toán, hủy cần người chịu trách nhiệm). Trang này dùng dữ liệu tự tải từ DMS bán hàng HTV để kiểm tra:

| STT | Giai đoạn | Nội dung |
|---|---|---|
| 1 | Báo cáo riêng | Dữ liệu DMS trình bày riêng, không dùng `data.json` |
| 2 | Đối chiếu với BH | So với DATA TỔNG / ĐƠN HÀNG theo số khung, số đơn hàng; dòng lệch là việc admin xem lại |
| 3 | Tự động hóa một phần | Phần khớp ổn định thì tự cập nhật, bắt đầu với LXX |

Làm trước với tài khoản DMS Phú Yên.

## Mục 0 "Tổng hợp" (29/12/2026)

Mở trang là vào mục này (khi JSON có `tong_hop`). Dùng cho: admin xem chênh lệch để sửa; GĐBH kiểm tra admin thao tác đúng; GĐBH, GĐĐL xem diễn biến mới từ HTV không cần chờ admin (kể cả khi admin nghỉ).

- Hai mốc thời gian: DMS tải lúc (`updated_vn`, mỗi giờ 7h10–18h10, trang tự tính lần tới) và bản BH đem đối chiếu (`bh_updated_vn`, Sheet đồng bộ 30 phút/lần). Ghi rõ cả hai có độ trễ.
- KPI như tab 1 Hàng hóa: Tồn kho, BO, LXX (ghi số Palisade), thêm **Xe trên đường** (BH không có). Mỗi ô: số DMS, số BH cùng định nghĩa, chênh; nhiều chi nhánh thì thêm dòng theo chi nhánh. Định nghĩa trong "Cách đọc số liệu" (script `tai_dms_bh.py`, hàm `bh_kpi()` và `DMS_BO`/`DMS_LXX`).
- A. Lệch với BH: từ 29/12/2026 chia cột **Cần kiểm tra** (lệch quá hạn) / **Cần cập nhật** (còn trong hạn) theo chi nhánh — không quy là lỗi của ai; dòng "Theo dõi" (BO đang map VIN); quy tắc hạn: `43. DMS ban hang/README.md` mục "Cần kiểm tra, cần cập nhật". JSON: mục lệch có `cot_loai` (cột Phân loại, sau cột Hạn nhập BH), `loai_lech` nhóm `lech` có `ss`/`ck`, nhóm `td`; gốc có `can_kiem_tra` {cn: n}, `can_cap_nhat`. Bảng chi tiết tô đỏ nhạt dòng cần kiểm tra, vàng nhạt dòng cần cập nhật; ô tìm nhận nhiều điều kiện `a | b`. Bảo lãnh chuyển sang bảng C ở cột phải. Trước đó: A. Phân loại lệch (bảng loại × chi nhánh, bấm dòng mở mục chi tiết đã lọc sẵn chữ `tim`, bấm số thì lọc thêm chi nhánh). B. Diễn biến mới từ HTV (mục `dien_bien`). Dòng ghi chú admin nghỉ nếu có. C. Lộ trình.
- Mục chi tiết không còn hàng KPI `tom_tat` và lộ trình (đã nằm ở Tổng hợp); JSON cũ không có `tong_hop` thì trang hiện như trước.
- **Thứ tự khối (30/12/2026, anh Khanh duyệt theo đánh giá giao diện):** nhận định → dòng tổng "N dòng cần kiểm tra" → ghi chú admin nghỉ (nếu có) → hai mốc thời gian → KPI → "Cách đọc số liệu" (`<details>` thu gọn: độ trễ, định nghĩa KPI) → hai cột A | B, C → D. Lộ trình (`<details>` thu gọn). `veTongHop()` trả `tongHTML + nghiHTML + phanDau + h`.
- **Quy ước giao diện (30/12/2026):** nút mục và chi nhánh dùng `.filter-btn` (chung.css); màu theo biến `--red/--amber/--green` (`.kpi.canh` màu vàng như chung.css); ô không có số là `DASH` (`<span class="dash">–</span>`; `batBam()` nhận ô có số bằng cách không có `.dash`); thanh trên cùng bọc `.dau-in` max 1600px cho thẳng lề với `.wrap`. Mục chi tiết: tiêu đề lấy đúng số của nút; đầu bảng giữ cố định khi cuộn (`#bang .table-wrap` cuộn riêng, `thead th` sticky); dòng sắp Cần kiểm tra → Cần cập nhật → còn lại; cột Phân loại là nhãn (`badge xau`/`badge canh`/`tag`, phần "quá hạn N ngày" chữ nhỏ dưới nhãn); cột Số khung, Ngày…, Hạn… không xuống dòng, cột BH ghi, Lệch… rộng tối thiểu 110px.

## Ghi chú "admin nghỉ" ở tab 1 Hàng hóa (29/12/2026)

`index.html` hàm `_loadAdminNghi()` (gọi sau khi tải `data.json`) đọc `dms_bh.json` → `admin_nghi`; mục nào có `ngay` = hôm nay thì hiện một dòng vàng nhạt trên hàng KPI tab 1: "Hôm nay admin bán hàng <chi nhánh> nghỉ (theo chấm công): dữ liệu <chi nhánh> có thể chưa được cập nhật trong ngày." Không ghi tên người (tab 1 không khoá). Cách xác định: `43. DMS ban hang/README.md` mục "Admin nghỉ".

## Dữ liệu `dms_bh.json`

Chưa có file thì trang hiện "Chưa có dữ liệu" và lộ trình. Trang không biết trước các cột của DMS: script ghi theo cấu trúc chung, thêm mục mới không cần sửa giao diện.

```json
{
  "updated_at": "ISO", "updated_vn": "dd/mm/yyyy hh:mm",
  "chi_nhanh": ["PY"],
  "giai_doan": 1,
  "bh_updated_vn": "dd/mm/yyyy hh:mm", "cham_cong_vn": "...",
  "admin_nghi": [{"cn": "NT", "ngay": "dd/mm/yyyy"}],
  "tong_hop": {
    "kpi": [{"id": "ton_kho|bo|lxx|tren_duong", "nhan": "...", "dinh_nghia": "...", "dms": {"NT": 0}, "dms_pal": {}, "bh": {} , "bh_pal": {}}],
    "loai_lech": [{"nhom": "lech|bl", "loai": "...", "muc": "chua_ban", "tim": "chữ lọc", "so": {"NT": 3}, "tong": 3}],
    "dien_bien": [{"loai": "Giao đến đại lý", "so": {"NT": 2}}]
  },
  "nhan_dinh": "1–2 câu kết luận",
  "tom_tat": [{"nhan": "...", "so": 5, "ghi_chu": "...", "canh_bao": false}],
  "muc": [{
    "id": "donhang", "ten": "nhãn nút", "tieu_de": "...", "mo_ta": "...", "ghi_chu": "...",
    "cot": ["Chi nhánh", "..."], "dong": [["PY", "..."]],
    "cot_cn": 0, "cot_so": [5], "cot_lech": 6
  }]
}
```

- `cot_cn`: chỉ số cột chi nhánh (`NT`/`PY`/`DL`) cho nút lọc; chi nhánh không có trong `chi_nhanh` thì nút mờ.
- `cot_so`: cột số (căn phải, định dạng vi-VN). `cot_lech`: cột có giá trị thì tô dòng là lệch.
- Cột STT do trang tự thêm.

## Nguồn dữ liệu

`dms_bh.json` do tác vụ máy phụ `ProjectA - Tai DMS ban hang` ghi qua GitHub API, **mỗi giờ 7h–18h** (`G:\My Drive\1. Project A\43. DMS ban hang\scripts\tai_dms_bh.py`). Quy tắc chỉ xem, không ghi vào DMS; API, báo cáo DMS, cách đối chiếu: `43. DMS ban hang/README.md`. 9 mục: Diễn biến mới, Xe chưa bán, Báo bán, Tình trạng xe, LXX/xuất kho, Trên đường, Bảo lãnh, Back order, Đơn hàng (trang thêm mục 0 Tổng hợp).

## Lưu ý

- Tài khoản, mật khẩu: `C:\Users\Nemo\.projecta\dms_bh.json` (ngoài Drive, không chép vào repo).
- Repo công khai: `dms_bh.json` tải được bằng đường dẫn trực tiếp như `data.json`. Không ghi tài khoản, mật khẩu DMS.

## Mục "Thanh toán HTV" (30/12/2026)

Cho KT, TGĐ xem dòng tiền phải trả HTV (anh Khanh). Dữ liệu: khóa gốc `thanh_toan` {`nhom`: [{ten, xe, gia, con, tra} theo chi nhánh], `tuan`: [{ten, tu, den, xe, con}], `cua_so`} và mục `thanh_toan` trong `muc` (từng xe). Cách phân nhóm, nguồn trường DMS: `43. DMS ban hang/README.md` mục "Thanh toán HTV".
- Trên cùng mục chi tiết (`veThanhToan()`): 4 ô (đã đến hạn chuyển nợ ngân hàng, đến hạn 7 ngày, còn phải trả nhóm 2–6, chưa có bảo lãnh), bảng A theo nhóm (bấm dòng lọc danh sách xe), bảng B lịch phải trả theo tuần (đã đến hạn, tuần này … 3 tuần nữa, sau đó; nhiều chi nhánh thì thêm cột từng chi nhánh). Đơn vị triệu đồng (`trieu()`), ô tiền trong bảng chi tiết rê chuột xem số đồng.
- Bảng chi tiết: cột Nhóm là nhãn (đến hạn 7 ngày vàng, đã thanh toán xanh, còn lại trung tính). Nhóm 6 "Đã đến hạn" không tô đỏ: ngân hàng trả thay HTV, công ty nhận nợ ngân hàng (anh Khanh 30/12/2026); thứ tự cột đặt tiền trước (Hạn TT, Còn ngày, Giá xe, Đã trả, Còn phải trả), Xuất kho, Duyệt đơn, Số đơn ở cuối.
