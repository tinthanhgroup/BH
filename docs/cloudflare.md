# Cloudflare Worker (bảo mật dữ liệu BH)

Bắt đầu 02/01/2027 (anh Khanh duyệt). Mục tiêu: chuyển repo sang riêng tư, trang chạy qua Worker; dữ liệu chỉ tải được sau khi đăng nhập. Tiến độ: `STATUS.md`.

## Kiến trúc

- `cloudflare/worker.js` + `cloudflare/wrangler.toml`. Worker `bh` trên tài khoản Cloudflare tinthanhgroup123, địa chỉ chạy thử `https://bh.tinthanhgroup.workers.dev` (dự kiến gắn `bh.hyundainhatrang.vn` khi IT chuyển DNS).
- Worker đọc file từ repo qua GitHub API (`Accept: application/vnd.github.raw`, token trong secret `GH_TOKEN`), lưu tạm 60 giây mỗi vùng.
- **Đăng nhập = mật khẩu nhóm hiện có** (Sheet Users, Apps Script "1. Tin Thanh Auth"): `index.html` gửi mật khẩu tới `/__auth/login`, Worker hỏi `AUTH_URL` (`checkPassword`), đúng thì cấp cookie `bh_s` (HttpOnly, ký HMAC bằng secret `SESSION_KEY`, hạn 8 giờ = `AUTH_SESSION_HOURS`). `/__auth/me` kiểm tra phiên, `/__auth/logout` xóa.
- Chưa đăng nhập chỉ tải được:
  - nguyên bản: `index.html`, `mobile.html`, trang tab 6 (`theo_doi_chinh_sach`, `quy_dinh_noi_bo`, `nhacungcap`), `tac_vu.html`, 2 file css, `kck.json`, `/__trang-thai/tac_vu.json` (nhánh `trang-thai`);
  - bản lọc: `data.json`, `data_history.json`, `data_weekly.json`, `data_monthly.json` bỏ các cột `giaVon, giaBan, ctHTV, quaKM, chiPhiKM, khaiThacPK, doanhSoPK, loiNhuanTam, congNo` (giữ tên khách đặt cọc, TVBH — anh Khanh chốt 02/01/2027); `dms_bh.json` chỉ còn `admin_nghi`.
  - còn lại: `.json` trả 401, `.html` chuyển về trang chủ. `.md`, `.py`, `.toml`, file ẩn, thư mục `cloudflare/` luôn 404.
- Đã đăng nhập: mọi file (chưa chặn theo nhóm).

## `index.html` ở hai địa chỉ

- `_CF` = đang mở từ `*.workers.dev` hoặc `bh.hyundainhatrang.vn`. Trên `github.io` mọi thứ chạy như cũ.
- Khi `_CF`: đăng nhập qua `/__auth/login`, đăng nhập xong **tải lại trang** để nhận dữ liệu đầy đủ (mở lại tab qua `#`); khôi phục phiên từ localStorage thì gọi `/__auth/me`, cookie hết hạn thì xóa phiên và tải lại; đăng xuất gọi `/__auth/logout`.
- Link iframe trong `index.html` là đường dẫn tương đối (chạy được ở cả hai địa chỉ). `tac_vu.html` đọc `/__trang-thai/tac_vu.json` khi `_CF`.

## Deploy

Khóa: `C:\Users\Nemo\.projecta\cloudflare.json` (`account_id`, `api_token`). Trong `cloudflare\`:

```powershell
$c=Get-Content "$env:USERPROFILE\.projecta\cloudflare.json" -Raw | ConvertFrom-Json
$env:CLOUDFLARE_API_TOKEN=$c.api_token; $env:CLOUDFLARE_ACCOUNT_ID=$c.account_id
npx --yes wrangler@latest deploy
```

Đổi secret: `<giá trị> | npx --yes wrangler@latest secret put GH_TOKEN` (không in giá trị ra màn hình). Đổi `SESSION_KEY` làm mọi người phải đăng nhập lại.

Cloudflare chặn truy cập tự động từ Python (403); kiểm tra bằng `curl.exe` hoặc trình duyệt.
