# Module Lợi nhuận xe (`loinhuan.html`, ô KPI "Lợi nhuận gộp" trong tab 2 BC Bán hàng)

Thêm 23/10/2026 theo yêu cầu anh Khanh (ban đầu làm tab 9 riêng, rồi thẻ 12, cuối cùng chuyển thành ô KPI cùng ngày). Ô KPI nằm cạnh ô Bảo Lộc (trước ô "Cập nhật lúc") hiện lợi nhuận gộp bình quân gia quyền của tháng ký mới nhất và chênh lệch so với tháng trước (đọc từ `loinhuan.json`, bộ `ky`); bấm vào ô mở cửa sổ nổi `#ln-modal` chứa `loinhuan.html?tab=ky` (iframe lazy-load lần mở đầu). Đóng bằng nút Đóng, Esc hoặc bấm nền. Mục đích: nhìn nhanh tỷ lệ lợi nhuận gộp từng chiếc xe, theo phiên bản, tháng và chi nhánh; mỗi xe là một ô vuông tô màu (6 mức: dưới 0%, 0–1, 1–2, 2–3, 3–4, từ 4%).

## Quyền xem

Quyền `ln` trong `_classifyGroup()` (`index.html`): chỉ **Admin, GĐ/PGĐ (gồm Tổng GĐ), Bán hàng thường**. MKT vẫn vào được tab 2 nhưng ô KPI này bị ẩn. Chi tiết và giới hạn của khoá client-side: `docs/giao-dien-va-phan-quyen.md`. File `loinhuan.json` chứa giá vốn, lợi nhuận, tên khách, số khung từng xe và **nằm trong repo công khai**, anh Khanh đã chấp nhận (23/10/2026). Không đưa thêm dữ liệu nhạy cảm vào file này khi chưa hỏi lại.

## Hai tab con

| Tab | Tháng của ô | Dùng để |
|---|---|---|
| Theo xe báo bán | Ngày báo bán DMS (`ngayBaoBan`) | Rà hỗ trợ HTV phải nhận (HTV tính chương trình theo tháng báo bán) |
| Theo xe ký | Ngày ký = ngày đặt cọc (`ngayDatCoc`) | Dự kiến lợi nhuận sớm hơn bản báo bán khoảng 1 tuần (trung vị 8 ngày từ ký đến báo bán) |

Tab "Theo xe ký" gồm cả xe đã phân xe chưa báo bán (hỗ trợ tạm tính theo chương trình gần nhất) và khách ký chưa có xe (danh sách nợ xe: **giá bán thực tế** trong bảng DS NỢ XE của file admin từ 05/12/2026 — admin chưa nhập thì ước theo trung vị; giá vốn, chi phí KM ước theo xe cùng phiên bản nếu chưa có số; phiên bản mới chưa có xe bán, vd. Palisade Hybrid, chưa ước được). Bảng mở ra tự cuộn sang phải để thấy các tháng gần nhất; thứ tự tháng vẫn từ T1 đến T mới nhất, hàng nút "Nhảy tới T1…T10" cuộn tới tháng chọn. Cột tháng mới nhất ghi "(đến dd/mm)" theo ngày cập nhật dữ liệu.

**Ký hiệu trên ô (24/10/2026):** màu = mức lợi nhuận; viền đen = nội bộ/ngang; viền đứt = ký chưa có xe; vạch dưới = chưa báo bán; sọc xám = chưa có giá; **tam giác góc = số ước tính** (gộp hai loại cũ "KM theo định mức" và "HTV chưa chắc", lý do ghi trong khung chi tiết). Ô 13px, tam giác đen có viền trắng mảnh để thấy trên mọi màu ô. Khung chi tiết (tooltip) nền trắng, kết quả "triệu · %" và mẫu màu ở đầu khung. Bảng cao vừa đến đáy cửa sổ. Nút nhảy tháng sáng mọi tháng đang hiện trong khung.

**Lọc theo mức lợi nhuận:** bấm ô "xe lỗ gộp" hoặc một mức màu trong chú giải (chọn được nhiều mức, bấm lại để bỏ, nút "Bỏ lọc màu"). Ô không thuộc mức chọn mờ đi, phiên bản không có xe thuộc mức đó bị ẩn, vị trí cuộn ngang giữ nguyên.

**Không dùng `chung.css`** (28/10/2026): chỉ đồng bộ font Be Vietnam Pro và màu nền/chữ/viền/xanh với chuẩn chung; bảng màu 6 mức lợi nhuận giữ nguyên. Điểm thiết kế do agent đánh giá giao diện chấm: 6,6/10 (23/10/2026), 7,5/10 sau các chỉnh sửa (24/10/2026). Còn lại chưa làm: tooltip nên nêu lý do "ước tính" ngay dưới kết quả; ghi chú "Cách tính" nằm dưới màn hình; bề ngang `.wrap` 1280px chỉ thấy 3 tháng ở màn 1920 (quy ước module, chưa đổi).

## Cách tính (một thông tin một nơi: chi tiết nghiệp vụ ở `9. KQKD/README.md` mục "Hỗ trợ bán hàng HTV theo xe")

Lợi nhuận gộp = giá bán − giá vốn − chi phí KM − hoa hồng môi giới + hỗ trợ HTV còn nhận, chia giá bán. Giá bán trong sheet đã gồm hỗ trợ CT HTV nên không cộng lại.

- **Chi phí KM:** cột CHI PHÍ KM của sheet; xe có ghi quà nhưng chưa có chi phí tính theo định mức tạm tính (anh Khanh chốt dùng tạm 23/10/2026, sẽ chỉnh): dán phim 2,0 (3M 2,5), camera HT 1,5, camera Miox 2,0, phủ gầm 2,7, lót sàn 0,5 triệu; BHTX 0,9–1,2% giá bán tùy dòng xe, BHTV 0,85%, BHVC 1,0%; bảo hiểm "HTV tặng" tính 0.
- **Hoa hồng môi giới:** sổ 641 TK 6418.12 của kế toán Nha Trang (7 xe, 58 triệu, ghép theo số khung hoặc tên khách). Chưa có sổ Đà Lạt, Bảo Lộc T1–T8.
- **Hỗ trợ HTV:** theo chương trình tháng báo bán (CV 722/2025 đến CV 114/2026), cùng mức cho xe tồn và xe mới mua, còn nhận = mức − phần đã giảm vào giá vốn; Palisade tồn trước 23/04 được bù chênh giá theo CV 177; xe nội bộ/ngang đại lý không có hỗ trợ.
- **Xe nội bộ:** xe là nội bộ khi chính chi nhánh bán cho khách ghi "Bán nội bộ" trong file lãi gộp kế toán (NT–PR, PY cả năm; ĐL–BL chỉ T9) hoặc tên khách là Hyundai/Tín Thanh. Dòng "Bán nội bộ" ở chi nhánh khác chỉ là lần chuyển xe giữa chi nhánh, lần bán lẻ cuối mới tính (sửa 23/10/2026, vd Creta 022832). Hiện 2026 không có xe nào bị đánh dấu nội bộ; xe nội bộ thật của ĐL, BL T1–T8 chưa biết vì chưa có file.

## Dữ liệu và cách làm mới

`loinhuan.json` (khoá `bb` và `ky`, mỗi khoá gồm `xe[]`, `loai`, `updated`) **tự làm mới mỗi ngày lúc 6h** (từ 02/11/2026, anh Khanh yêu cầu): tác vụ `ProjectA - Loi nhuan BH` trên máy phụ chạy `G:\My Drive\1. Project A\dashboard\loinhuan_len_bh.py`, số liệu khác bản trên GitHub thì đẩy qua GitHub API (log `dashboard/log/loinhuan_len_bh.log`). Sửa trên Sheet thì trang đổi theo vào sáng hôm sau; cần ngay thì chạy tay script đó trên máy phụ. File được dựng từ `data.json` (cột QUÀ KM, CHI PHÍ KM… do `TinThanh_AutoSync.gs` xuất từ 23/10/2026) cộng bảng mức hỗ trợ HTV, định mức KM và hoa hồng môi giới. Bộ script tính nằm ở Project A: `G:\My Drive\1. Project A\9. KQKD\scripts\loi_nhuan_xe\` (README trong thư mục: cách chạy, nơi sửa định mức KM, mức hỗ trợ HTV tháng mới, hoa hồng môi giới, các điểm còn tạm tính). Không lưu script trong repo BH này.

Trang đứng riêng, không có `<h1>` và chỉ nền sáng (theo quy ước các trang module nhúng iframe); tải `loinhuan.json` cùng thư mục bằng `fetch`.
