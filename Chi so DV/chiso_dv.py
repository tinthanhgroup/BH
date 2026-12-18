"""Tính 10 chỉ số Dịch vụ theo tháng × chi nhánh (NT, PY, ĐL, BL) → C:\\Data\\BH\\chiso_dv.json
cho mục "3.2 Radar chỉ số" (chiso_dv.html) của tab 3 BC Dịch vụ.

Nguồn (thư mục 13. DV - Master Data trên Drive, máy phụ làm mới 19h hằng ngày):
  - Master Data Tin Thanh 2.xlsx, sheet PBI: lệnh theo ngày vào xưởng (đã loại Hủy/Nội bộ/PDI/... theo sheet "Loai tru")
  - Doanh thu.xlsx, sheet Data DT: doanh thu theo ngày thanh toán, cột "Giá trị" (trước thuế)
  - C:\\Data\\BH\\chitieu_dv.json: chỉ tiêu doanh thu nội bộ (NT, PY, LD = ĐL + BL)
Quy tắc doanh thu giống TinThanh_DichVu_Sync.gs: bỏ lệnh không có trong Master Data, lệnh Bảo hành,
khách hàng Cty Tín Thanh. Doanh thu LD tách ĐL/BL theo chi nhánh của RO trong Master Data.
JSON chỉ có số tổng hợp, không có biển số, tên khách, số RO.

Chạy: python -X utf8 "C:\\Data\\BH\\Chi so DV\\chiso_dv.py" [--tu 2026-01]
"""
import argparse, json, re, sys, unicodedata
from datetime import date, datetime, timedelta
from pathlib import Path
import pandas as pd

GOC = Path(r"G:\My Drive\1. Project A\13. DV - Master Data")
BH = Path(r"C:\Data\BH")
CN = ["NT", "PY", "ĐL", "BL"]
CN_CT = {"NT": "NT", "PY": "PY", "ĐL": "LD", "BL": "LD"}  # chi nhánh → mã chỉ tiêu

CHI_SO = [  # 8 trục radar: id, tên, đơn vị, nhóm, cách tính, trần quy điểm (None = không chặn)
    ("dat_ct", "% đạt chỉ tiêu DT", "%", "Hiệu quả", "Doanh thu thường xuyên ÷ chỉ tiêu nội bộ tháng. Chỉ tiêu Lâm Đồng chia cho ĐL, BL theo tỷ trọng doanh thu thường xuyên 12 tháng trước (ước tính). Quy điểm chặn ở 100%.", 100),
    ("dt_luot", "DT bình quân/lượt", "triệu đồng", "Hiệu quả", "Doanh thu thường xuyên ÷ số lệnh có doanh thu trong tháng.", None),
    ("ty_gtgt", "Tỷ lệ doanh thu GTGT", "%", "Hiệu quả", "Tiền công các mã GTGT (Quy uoc DV GTGT v3.xlsx, chuẩn trang Tra cứu GTGT) ÷ doanh thu thường xuyên, chưa VAT; chưa gồm phụ gia (vật tư).", None),
    ("tt_dt", "Tăng trưởng doanh thu", "%", "Hiệu quả", "Doanh thu thường xuyên so cùng kỳ năm trước (tháng đang chạy: so cùng số ngày).", None),
    ("dt_cvdv", "DT bình quân/CVDV", "triệu đồng", "Năng suất", "Doanh thu thường xuyên ÷ số CVDV mở từ 20 lệnh trong tháng (danh sách sheet CVDV).", None),
    ("luot_cvdv", "Lượt xe/CVDV/ngày", "lượt", "Năng suất", "Số lệnh ÷ số CVDV mở từ 20 lệnh ÷ ngày làm việc.", None),
    ("ty_bd", "Tỷ trọng bảo dưỡng", "%", "Khách hàng", "Lệnh bảo dưỡng định kỳ ÷ tổng lệnh.", None),
    ("quay_lai", "Tỷ lệ xe quay lại", "%", "Khách hàng", "Xe vào xưởng trong tháng đã từng vào bất kỳ xưởng Tín Thanh trong 12 tháng trước đó.", None),
]
THAM_KHAO = [  # chỉ hiện trong bảng, không vẽ radar (quy mô, cơ cấu: không phải tốt/xấu)
    ("luot", "Lượt xe/ngày", "lượt", "Lệnh không trùng theo ngày vào xưởng ÷ ngày làm việc (thứ Hai–thứ Bảy). Quy mô xưởng."),
    ("dt", "Doanh thu thường xuyên", "triệu đồng", "Doanh thu trước thuế theo ngày thanh toán; bỏ bảo hành, xe Cty Tín Thanh, lệnh ngoài Master Data, lệnh xe ngập."),
    ("dt_ngap", "Doanh thu xe ngập", "triệu đồng", "Lệnh trong danh sách xe ngập (Dropbox 2. DV/Data/12. Xe ngap nuoc), đã bỏ khỏi mọi chỉ số."),
    ("ty_scc", "Tỷ trọng SCC", "%", "Lệnh sửa chữa chung ÷ tổng lệnh. Cơ cấu, không phải tốt/xấu."),
    ("ty_ds", "Tỷ trọng đồng sơn", "%", "Lệnh Bảo hiểm + Đồng sơn tiền mặt ÷ tổng lệnh. Cơ cấu, không phải tốt/xấu."),
    ("tt_luot", "Tăng trưởng lượt xe", "%", "Số lệnh so cùng kỳ năm trước."),
    ("_so_lenh", "Số lệnh trong tháng", "lệnh", ""),
    ("_so_cvdv", "Số CVDV (từ 20 lệnh)", "người", ""),
]
QUY_UOC = Path(r"G:\My Drive\1. Project A\19. Tu van GTGT\Quy uoc DV GTGT v3.xlsx")
NGAP_DIR = Path(r"C:\Users\Nemo\Dropbox\1. Bao cao Tin Thanh\2. DV\Data\12. Xe ngap nuoc")  # như so_sanh_cn.py (KQKD)
CN_DMS = {"Nha Trang": ("NT",), "Phú Yên": ("PY",), "Lâm Đồng": ("ĐL", "BL")}
KQKD = Path(r"G:\My Drive\1. Project A\9. KQKD\3. Nhan xet")
MA_KQKD = {"ĐL": "dl", "BL": "bl", "PY": "py", "NT": "nt"}
SS_KEY = {"ĐL": "DV ĐL", "BL": "DV BL", "PY": "DV PY", "NT": "DV NT"}
GOC_BAT_THUONG = {"2025-11", "2025-12"}   # kỳ gốc lũ + thiếu dữ liệu DMS: không tính tăng trưởng của 11–12/2026
NGUONG_CVDV = 20
GHI_CHU_THANG = {  # ghi chú riêng tháng cho radar tab 8 KQKD (nguồn: 9. KQKD/scripts/bang_ke_loi.py)
    "2026-09": ["Bảo Lộc: vật tư sơn tháng 9 có thể gồm 8,7 triệu ghi 2 lần (chứng từ nội bộ NB 09/09-26), đang chờ kế toán giải trình."],
}


def ro_xe_ngap():
    ro = set()
    for f in NGAP_DIR.glob("*.xlsx"):
        if f.name.startswith("~$"):
            continue
        for sh, df in pd.read_excel(f, sheet_name=None, header=None).items():
            for v in df.values.ravel():
                ro.update(re.findall(r"(VC0\d\d-\d{6}-\d{3})", str(v)))
    return ro


def khong_dau(s):
    s = unicodedata.normalize("NFD", str(s or "")).replace("đ", "d").replace("Đ", "D")
    return re.sub(r"[\u0300-\u036f]", "", s).strip().lower()


def ngay_lam_viec(y, m, den=None):
    d = date(y, m, 1)
    n = 0
    while d.month == m and (den is None or d <= den):
        n += d.weekday() != 6
        d += timedelta(days=1)
    return n


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--tu", default="2026-01", help="tháng đầu tiên xuất ra (yyyy-mm)")
    ap.add_argument("--kqkd", action="store_true", help="ghi thêm radar_dv.json vào các thư mục 'Trang KQKD T<MM>-<YYYY>' (tab 8 KQKD)")
    a = ap.parse_args()

    ngap = ro_xe_ngap()
    pbi = pd.read_excel(GOC / "Master Data Tin Thanh 2.xlsx", sheet_name="PBI",
                        usecols=["RO", "'Biển số", "Phân loại", "Người lập", "Nội dung", "Day", "Month", "Year", "Chi nhánh"])
    pbi = pbi.dropna(subset=["RO", "Year", "Month", "Day"])
    pbi["RO"] = pbi["RO"].astype(str).str.strip()
    pbi["ngay"] = pd.to_datetime(dict(year=pbi.Year.astype(int), month=pbi.Month.astype(int), day=pbi.Day.astype(int)))
    pbi["bs"] = pbi["'Biển số"].astype(str).str.replace(r"[^0-9A-Za-z]", "", regex=True).str.upper()
    pbi = pbi.sort_values("ngay").drop_duplicates("RO")  # RO không trùng
    pbi = pbi[pbi["Chi nhánh"].isin(CN)]
    ro_cn = dict(zip(pbi.RO, pbi["Chi nhánh"]))
    ro_pl = dict(zip(pbi.RO, pbi["Phân loại"]))
    pbi_all = pbi                                   # gồm xe ngập: chỉ dùng cho tỷ lệ quay lại (lịch sử xe)
    pbi = pbi[~pbi.RO.isin(ngap)]

    cv = pd.read_excel(GOC / "Master Data Tin Thanh 2.xlsx", sheet_name="CVDV")
    ds_cvdv = {str(x).strip().upper() for x in cv["Người lập (DMS)"].dropna()} - {"SYSADMIN"}

    dt = pd.read_excel(GOC / "Doanh thu.xlsx", sheet_name="Data DT",
                       usecols=["Ngày thanh toán", "Giá trị", "RO", "Khách hàng"])
    dt["RO"] = dt["RO"].astype(str).str.strip()
    dt["ngay"] = pd.to_datetime(dt["Ngày thanh toán"], errors="coerce")
    dt["cn"] = dt.RO.map(ro_cn)
    dt = dt[dt.cn.notna() & dt.ngay.notna()]
    dt = dt[dt.RO.map(ro_pl) != "Bảo hành"]
    dt = dt[~dt["Khách hàng"].map(khong_dau).str.contains("tin thanh")]
    dt["Giá trị"] = pd.to_numeric(dt["Giá trị"], errors="coerce").fillna(0)
    dt["ym"] = dt.ngay.dt.strftime("%Y-%m")
    dt_ngap = dt[dt.RO.isin(ngap)]
    dt = dt[~dt.RO.isin(ngap)]                       # doanh thu thường xuyên

    ct = json.loads((BH / "chitieu_dv.json").read_text(encoding="utf8"))["thang"]

    # Doanh thu GTGT theo chuẩn project 19: dòng công có mã GTGT trong quy ước, chưa VAT, theo ngày thanh toán
    import openpyxl
    from python_calamine import CalamineWorkbook
    wq = openpyxl.load_workbook(QUY_UOC, read_only=True, data_only=True)
    ma_gtgt = {(str(r[1]).strip(), str(r[2]).strip().upper())
               for r in wq.worksheets[0].iter_rows(min_row=2, values_only=True) if r[1] and r[2] and r[4] == "GTGT"}
    ro_hop_le = set(dt.RO)                    # lệnh đã qua bộ lọc doanh thu thường xuyên
    wb = CalamineWorkbook.from_path(str(GOC / "QR-Chi tiet Ro.xlsx"))
    qr = next(wb.get_sheet_by_name(s).to_python() for s in wb.sheet_names if "chi tiet Ro" in s)
    k = {c: i for i, c in enumerate(qr[0]) if c}
    gtgt = {}
    for r in qr[1:]:
        ro = str(r[k["Ro"]] or "").strip()
        if ro not in ro_hop_le or r[k["Đối tượng thanh toán"]] in ("LOCAL", "ROWARRANTY"):
            continue
        ma_dv = str(r[k["Mã công việc"]] or "").strip().upper()
        if not any((c, ma_dv) in ma_gtgt for c in CN_DMS.get(r[k["Chi nhánh"]], ())):
            continue
        ym = str(r[k["Ngày thanh toán"]])[:7]
        gtgt[(ym, ro_cn[ro])] = gtgt.get((ym, ro_cn[ro]), 0) + (r[k["Thành tiền chưa có VAT"]] or 0)

    dt_thang = dt.groupby(["ym", "cn"])["Giá trị"].sum()   # doanh thu thường xuyên theo tháng × chi nhánh

    cuoi = min(pbi.ngay.max(), dt.ngay.max()).date()  # ngày có dữ liệu cuối
    y0, m0 = map(int, a.tu.split("-"))
    thang_ra = []
    y, m = y0, m0
    while (y, m) <= (cuoi.year, cuoi.month):
        thang_ra.append((y, m))
        y, m = (y + 1, 1) if m == 12 else (y, m + 1)

    def loc(df, y, m, den_ngay=None):
        x = df[(df.ngay.dt.year == y) & (df.ngay.dt.month == m)]
        if den_ngay:
            x = x[x.ngay.dt.day <= den_ngay]
        return x

    def ty_trong_ld(y, m):
        """Tỷ trọng doanh thu thường xuyên ĐL, BL trong 12 tháng trước tháng y-m (chia chỉ tiêu Lâm Đồng)."""
        ks = [f"{(y * 12 + m - 2 - i) // 12}-{(y * 12 + m - 2 - i) % 12 + 1:02d}" for i in range(12)]
        v = {c: sum(dt_thang.get((k_, c), 0) for k_ in ks) for c in ("ĐL", "BL")}
        tong = v["ĐL"] + v["BL"]
        return {c: v[c] / tong for c in v} if tong else {"ĐL": 0.5, "BL": 0.5}

    ket = {}
    for (y, m) in thang_ra:
        ym = f"{y}-{m:02d}"
        dang_chay = (y, m) == (cuoi.year, cuoi.month) and (cuoi + timedelta(days=1)).month == m
        den = cuoi.day if dang_chay else None
        nlv = ngay_lam_viec(y, m, cuoi if dang_chay else None)
        p, d = loc(pbi, y, m), loc(dt, y, m)
        p_cu, d_cu = loc(pbi, y - 1, m, den), loc(dt, y - 1, m, den)
        dau = pd.Timestamp(y, m, 1)
        truoc = pbi_all[(pbi_all.ngay < dau) & (pbi_all.ngay >= dau - pd.DateOffset(months=12))]
        xe_truoc = set(truoc.bs)
        tt_ld = ty_trong_ld(y, m)
        goc_xau = f"{y - 1}-{m:02d}" in GOC_BAT_THUONG
        canh_bao = []
        hcd = p["Nội dung"].astype(str).str.contains("HCD", case=False).sum()
        if len(p) and hcd / len(p) >= 0.05:
            canh_bao.append(f"Tháng có chương trình HCD (kiểm tra xe): {hcd} lệnh ({hcd / len(p) * 100:.0f}% số lệnh), nên lượt xe và tỷ trọng SCC cao hơn thường lệ, doanh thu/lượt thấp hơn.")
        thang = {}
        for c in CN:
            pc, dc = p[p["Chi nhánh"] == c], d[d.cn == c]
            so_ro = len(pc)
            doanh_thu = dc["Giá trị"].sum()
            ro_dt = dc.RO.nunique()
            cvdv = pc["Người lập"].astype(str).str.strip().str.upper()
            dem = cvdv[cvdv.isin(ds_cvdv)].value_counts()
            so_cv = int((dem >= NGUONG_CVDV).sum()) or int((dem > 0).sum())
            ct_t = (ct.get(ym) or {}).get(CN_CT[c])
            if ct_t and CN_CT[c] == "LD":
                ct_t = ct_t * tt_ld[c]
            if ct_t and dang_chay:  # tháng đang chạy: so với chỉ tiêu chia theo ngày làm việc đã qua
                ct_t = ct_t * nlv / ngay_lam_viec(y, m)
            ro_cu = (p_cu["Chi nhánh"] == c).sum()
            dt_cu = d_cu[d_cu.cn == c]["Giá trị"].sum()
            # Cùng kỳ bất thường: 11–12/2025 (lũ, thiếu dữ liệu) hoặc thấp hơn 70% trung vị tháng năm trước
            he_so = nlv / ngay_lam_viec(y, m)
            tb_ro = pbi[(pbi.ngay.dt.year == y - 1) & (pbi["Chi nhánh"] == c)].groupby(pbi.ngay.dt.month).size().median()
            tb_dt = dt[(dt.ngay.dt.year == y - 1) & (dt.cn == c)].groupby(dt.ngay.dt.month)["Giá trị"].sum().median()
            thieu_ro = goc_xau or (not (ro_cu >= 0.7 * tb_ro * he_so) if tb_ro == tb_ro else True)
            thieu_dt = goc_xau or (not (dt_cu >= 0.7 * tb_dt * he_so) if tb_dt == tb_dt else True)
            xe = set(pc.bs)
            pl = pc["Phân loại"].value_counts()
            thang[c] = {
                "dat_ct": round(doanh_thu / 1e6 / ct_t * 100, 1) if ct_t else None,
                "dt_luot": round(doanh_thu / 1e6 / ro_dt, 2) if ro_dt else None,
                "dt_cvdv": round(doanh_thu / 1e6 / so_cv) if so_cv else None,
                "luot_cvdv": round(so_ro / so_cv / nlv, 1) if so_cv and nlv else None,
                "ty_gtgt": round(gtgt.get((ym, c), 0) / doanh_thu * 100, 2) if doanh_thu else None,
                "tt_dt": round((doanh_thu / dt_cu - 1) * 100, 1) if dt_cu and not thieu_dt else None,
                "ty_bd": round(pl.get("BD", 0) / so_ro * 100, 1) if so_ro else None,
                "quay_lai": round(len(xe & xe_truoc) / len(xe) * 100, 1) if xe else None,
                "luot": round(so_ro / nlv, 1) if nlv else None,
                "dt": round(doanh_thu / 1e6),
                "dt_ngap": round(dt_ngap[(dt_ngap.ym == ym) & (dt_ngap.cn == c)]["Giá trị"].sum() / 1e6),
                "ty_scc": round(pl.get("SCC", 0) / so_ro * 100, 1) if so_ro else None,
                "ty_ds": round((pl.get("Bảo hiểm", 0) + pl.get("Đồng sơn tiền mặt", 0)) / so_ro * 100, 1) if so_ro else None,
                "tt_luot": round((so_ro / ro_cu - 1) * 100, 1) if ro_cu and not thieu_ro else None,
                "_so_lenh": so_ro, "_so_cvdv": so_cv,
                "_thieu_cung_ky": [k_ for k_, v in (("tt_luot", thieu_ro), ("tt_dt", thieu_dt)) if v],
                "_ct_uoc_tinh": CN_CT[c] == "LD",
            }
        ket[ym] = {"ngay_lam_viec": nlv, "den_ngay": cuoi.isoformat() if dang_chay else None,
                   "goc_bat_thuong": goc_xau, "canh_bao": canh_bao, "chi_nhanh": thang}

    out = {
        "nguon": "13. DV - Master Data: Master Data Tin Thanh 2.xlsx (PBI, CVDV), Doanh thu.xlsx (Data DT), QR-Chi tiet Ro.xlsx; chitieu_dv.json; danh sách lệnh xe ngập",
        "cap_nhat": datetime.now().strftime("%d/%m/%Y %H:%M"),
        "du_lieu_den": cuoi.strftime("%d/%m/%Y"),
        "chi_nhanh": CN,
        "chi_so": [dict(id=i, ten=t, don_vi=u, nhom=g, cach_tinh=n, tran=tr) for i, t, u, g, n, tr in CHI_SO],
        "tham_khao": [dict(id=i, ten=t, don_vi=u, cach_tinh=n) for i, t, u, n in THAM_KHAO],
        "thang": ket,
    }
    (BH / "chiso_dv.json").write_text(json.dumps(out, ensure_ascii=False, indent=1), encoding="utf8")
    print("Đã ghi", BH / "chiso_dv.json", "-", len(ket), "tháng, dữ liệu đến", out["du_lieu_den"], "- RO xe ngập:", len(ngap))
    if a.kqkd:
        ghi_kqkd(ket)


def ghi_kqkd(ket):
    """radar_dv.json cho tab 8 (KQKD, mã hóa), cùng dạng dòng với xuong.json, tháng đã chốt sổ:
    biên gộp thường xuyên (từ ss.json của so_sanh_cn.py) + 3 chỉ số DMS + ghi chú riêng tháng (chi_tieu "_ghi_chu")."""
    lay = [("ty_gtgt", "Doanh thu GTGT/doanh thu", "cao", None, "Tiền công mã GTGT (chuẩn Tra cứu GTGT) ÷ doanh thu DMS thường xuyên, chưa VAT; chưa gồm phụ gia."),
           ("dat_ct", "% đạt chỉ tiêu doanh thu", "cao", 100, "Doanh thu DMS thường xuyên ÷ chỉ tiêu nội bộ; chỉ tiêu Lâm Đồng chia ĐL, BL theo tỷ trọng doanh thu 12 tháng trước (ước tính)."),
           ("quay_lai", "Tỷ lệ xe quay lại", "cao", None, "Xe vào xưởng trong tháng đã từng vào xưởng Tín Thanh trong 12 tháng trước.")]
    for d in sorted(KQKD.glob("Trang KQKD T*-*")):
        mm = re.match(r"Trang KQKD T(\d\d)-(\d{4})$", d.name)
        if not mm or f"{mm[2]}-{mm[1]}" not in ket:
            continue
        ym = f"{mm[2]}-{mm[1]}"
        t = ket[ym]
        rows = []
        f_ss = d / "ss.json"
        if f_ss.exists():
            kq = json.loads(f_ss.read_text(encoding="utf8"))["kq"]
            bien = {}
            for c in CN:
                x = kq.get(SS_KEY[c])
                bien[MA_KQKD[c]] = round((x["dt"] - x["gv"] - x.get("lg_ngap", 0)) / x["dt_tx"] * 100, 2) if x and x.get("dt_tx") else None
            rows.append(dict(chi_tieu="Biên gộp thường xuyên", don_vi="%", huong="cao", nhom="KQKD",
                             ghi_chu="(Doanh thu − giá vốn − lãi gộp xe ngập ước tính) ÷ doanh thu thường xuyên; bán nội bộ bằng giá vốn không có lãi.", **bien))
        rows += [dict(chi_tieu=ten, don_vi="%", huong=h, nhom="DMS", tran=tr, ghi_chu=g,
                      **{MA_KQKD[c]: t["chi_nhanh"][c][i] for c in CN}) for i, ten, h, tr, g in lay]
        for g in GHI_CHU_THANG.get(ym, []) + t["canh_bao"]:
            rows.append(dict(chi_tieu="_ghi_chu", noi_dung=g))
        (d / "radar_dv.json").write_text(json.dumps(rows, ensure_ascii=False, indent=1), encoding="utf8")
        print("Đã ghi", d / "radar_dv.json", "(có biên gộp)" if f_ss.exists() else "(CHƯA có ss.json: thiếu biên gộp thường xuyên)")


if __name__ == "__main__":
    sys.exit(main())
