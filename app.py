import streamlit as st
import csv
import io
from datetime import date, timedelta
from calendar import monthrange

# ============================================================
# SAVORA 4.2 | ỨNG DỤNG QUẢN LÝ TIỀN GỬI TIẾT KIỆM
# Chỉ sử dụng Streamlit và thư viện có sẵn của Python
# ============================================================

st.set_page_config(
    page_title="SAVORA | Ngân hàng số",
    page_icon="💎",
    layout="wide",
    initial_sidebar_state="expanded"
)

# ============================================================
# 1. GIAO DIỆN: nền sáng, chữ đậm, một màu nhấn duy nhất
#    Chữ #1F2937 | Chữ phụ #4B5563 | Viền #D1D5DB | Nhấn #1D4ED8
# ============================================================

st.markdown("""
<style>
.stApp { background: #F8FAFC; color: #1F2937; }
.block-container { max-width: 1400px; padding-top: 3rem; padding-bottom: 3rem; }
header[data-testid="stHeader"] { background: #F8FAFC; }

h1, h2, h3, h4 { color: #111827 !important; }
[data-testid="stMarkdownContainer"] p,
[data-testid="stMarkdownContainer"] li,
[data-testid="stWidgetLabel"] p,
[data-testid="stRadio"] p { color: #1F2937; }
[data-testid="stCaptionContainer"] p { color: #4B5563; }

[data-testid="stSidebar"] { background: #FFFFFF; border-right: 1px solid #D1D5DB; }

[data-testid="stMetric"], [data-testid="stForm"], [data-testid="stExpander"] {
    background: #FFFFFF;
    border: 1px solid #D1D5DB;
    border-radius: 12px;
}
[data-testid="stMetric"], [data-testid="stForm"] { padding: 16px; }
[data-testid="stMetricLabel"] p { color: #4B5563; }
[data-testid="stMetricValue"] { color: #111827; font-weight: 700; font-size: 1.5rem; }

.stTextInput input, .stNumberInput input, .stDateInput input {
    background: #FFFFFF; color: #111827; -webkit-text-fill-color: #111827;
}

/* Nút chính: nền xanh, chữ trắng. Nút phụ: nền trắng, chữ xanh */
.stButton button, .stDownloadButton button, .stFormSubmitButton button {
    background: #FFFFFF; border: 1px solid #1D4ED8; border-radius: 8px;
}
.stButton button p, .stDownloadButton button p, .stFormSubmitButton button p {
    color: #1D4ED8 !important; font-weight: 600;
}
.stButton button[kind="primary"] { background: #1D4ED8; }
.stButton button[kind="primary"] p { color: #FFFFFF !important; }

.hero, .bank-card, .money-box {
    background: #FFFFFF; border: 1px solid #D1D5DB; border-radius: 12px;
}
.hero { padding: 22px 26px; margin-bottom: 18px; border-left: 6px solid #1D4ED8; }
.hero h2 { margin: 0; padding: 0; }
.bank-card { padding: 18px; margin-bottom: 12px; }
.bank-card-title { font-size: 16px; font-weight: 700; color: #111827; }
.money-box { padding: 8px 12px; margin: -4px 0 12px 0; background: #EFF6FF; border-color: #BFDBFE; }
.money-value { font-size: 17px; font-weight: 700; color: #1E3A8A; }
.money-note { font-size: 12px; color: #374151; }
</style>
""", unsafe_allow_html=True)

MAU_BIEU_DO = "#1D4ED8"

# ============================================================
# 2. DỮ LIỆU MẶC ĐỊNH
# ============================================================

LAI_SUAT_MAU = {1: 2.0, 2: 2.5, 3: 3.5, 6: 4.5, 9: 4.8,
                12: 5.5, 18: 5.6, 24: 5.8, 36: 5.9}

# ty_gia: số VND đổi 1 đơn vị ngoại tệ.
# Giá trị mẫu tham khảo tỷ giá mua chuyển khoản Vietcombank (11/2026),
# người dùng có thể sửa trực tiếp ở thanh bên.
NGOAI_TE = {
    "VND": {"ten": "Việt Nam Đồng", "doc": "đồng", "ky_hieu": "₫", "le": 0, "ty_gia": 1.0},
    "USD": {"ten": "Đô la Mỹ", "doc": "đô la Mỹ", "ky_hieu": "$", "le": 2, "ty_gia": 25650.0},
    "EUR": {"ten": "Euro", "doc": "euro", "ky_hieu": "€", "le": 2, "ty_gia": 27912.0},
    "GBP": {"ten": "Bảng Anh", "doc": "bảng Anh", "ky_hieu": "£", "le": 2, "ty_gia": 33352.0},
    "JPY": {"ten": "Yên Nhật", "doc": "yên Nhật", "ky_hieu": "¥", "le": 0, "ty_gia": 157.83},
    "CNY": {"ten": "Nhân dân tệ", "doc": "nhân dân tệ", "ky_hieu": "CN¥", "le": 2, "ty_gia": 3817.0},
    "KRW": {"ten": "Won Hàn Quốc", "doc": "won", "ky_hieu": "₩", "le": 0, "ty_gia": 18.52},
    "SGD": {"ten": "Đô la Singapore", "doc": "đô la Singapore", "ky_hieu": "S$", "le": 2, "ty_gia": 19709.0},
    "AUD": {"ten": "Đô la Úc", "doc": "đô la Úc", "ky_hieu": "A$", "le": 2, "ty_gia": 16930.0},
}

for khoa, gia_tri in {
    "giao_dich": [],
    "thay_doi_lai_suat": [],
    "ket_qua_co_ky_han": None,
    "ket_qua_khong_ky_han": None,
    "ket_qua_so_sanh": None,
    "ket_qua_muc_tieu": None,
    "ty_gia": {m: t["ty_gia"] for m, t in NGOAI_TE.items()},
}.items():
    if khoa not in st.session_state:
        st.session_state[khoa] = gia_tri

# Mọi phép tính và dữ liệu lưu trữ đều dùng VND.
# Ngoại tệ chỉ được quy đổi ở khâu nhập và hiển thị.
MA_TIEN = "VND"
TY_GIA = 1.0


# ============================================================
# 3. HÀM HỖ TRỢ
# ============================================================

def quy_doi(so_vnd):
    """Đổi từ VND sang loại tiền đang chọn."""
    return round(so_vnd / TY_GIA, NGOAI_TE[MA_TIEN]["le"])


def viet_so(so, le):
    """Định dạng kiểu Việt Nam: 1.234.567,89"""
    chuoi = f"{so:,.{le}f}"
    return chuoi.replace(",", "_").replace(".", ",").replace("_", ".")


def dinh_dang_tien(so_vnd):
    tien = NGOAI_TE[MA_TIEN]
    return viet_so(quy_doi(so_vnd), tien["le"]) + " " + tien["ky_hieu"]


def phan_tich_so(chuoi):
    """
    Đọc số người dùng gõ: 10000 | 10.000 | 1.234,56 | 10.5
    Dấu cuối cùng được coi là dấu thập phân nếu chỉ có 1-2 chữ số theo sau.
    """
    sach = "".join(c for c in chuoi if c.isdigit() or c in ".,")
    vi_tri = max(sach.rfind("."), sach.rfind(","))
    phan_le = ""
    if vi_tri >= 0 and len(sach) - vi_tri - 1 in (1, 2):
        sach, phan_le = sach[:vi_tri], sach[vi_tri + 1:]
    phan_nguyen = "".join(c for c in sach if c.isdigit())
    if not phan_nguyen and not phan_le:
        return 0.0
    return float((phan_nguyen or "0") + "." + (phan_le or "0"))


def doc_nhom_so(n, day_du):
    """Đọc nhóm tối đa ba chữ số. day_du=True khi phía trước còn nhóm khác."""
    chu_so = ["không", "một", "hai", "ba", "bốn",
              "năm", "sáu", "bảy", "tám", "chín"]
    tram, chuc, don_vi = n // 100, (n % 100) // 10, n % 10
    ket_qua = []

    if tram > 0 or day_du:
        ket_qua.append(chu_so[tram] + " trăm")

    if chuc > 1:
        ket_qua.append(chu_so[chuc] + " mươi")
    elif chuc == 1:
        ket_qua.append("mười")
    elif don_vi > 0 and ket_qua:
        ket_qua.append("lẻ")

    if don_vi == 1 and chuc > 1:
        ket_qua.append("mốt")
    elif don_vi == 5 and chuc > 0:
        ket_qua.append("lăm")
    elif don_vi > 0:
        ket_qua.append(chu_so[don_vi])

    return " ".join(ket_qua)


def doc_so_nguyen(n):
    if n == 0:
        return "không"

    ten_nhom = ["", "nghìn", "triệu", "tỷ", "nghìn tỷ", "triệu tỷ"]
    cac_nhom = []
    while n > 0:
        cac_nhom.append(n % 1000)
        n //= 1000

    if len(cac_nhom) > len(ten_nhom):
        return "số quá lớn"

    ket_qua = []
    for vi_tri in range(len(cac_nhom) - 1, -1, -1):
        nhom = cac_nhom[vi_tri]
        if nhom == 0:
            continue
        chu = doc_nhom_so(nhom, day_du=bool(ket_qua))
        ket_qua.append((chu + " " + ten_nhom[vi_tri]).strip())

    return " ".join(ket_qua)


def tien_bang_chu(so_vnd):
    """Đọc số tiền (theo loại tiền đang chọn) thành chữ."""
    so = quy_doi(so_vnd)
    nguyen = int(so)
    le = int(round((so - nguyen) * 100))
    chu = doc_so_nguyen(nguyen)
    if le:
        chu += " phẩy " + ("không " if le < 10 else "") + doc_so_nguyen(le)
    return (chu + " " + NGOAI_TE[MA_TIEN]["doc"]).capitalize() \
        if MA_TIEN == "VND" else \
        chu[0].upper() + chu[1:] + " " + NGOAI_TE[MA_TIEN]["doc"]


def lam_tron_dep(so):
    """Làm tròn giá trị gợi ý về 2 chữ số có nghĩa."""
    return float(f"{so:.2g}")


def gia_tri_goi_y(so_vnd):
    if MA_TIEN == "VND":
        return str(int(so_vnd))
    so = lam_tron_dep(so_vnd / TY_GIA)
    return str(int(so))


def nhap_tien(nhan, mac_dinh_vnd, khoa):
    """Nhập số tiền theo loại tiền đang chọn, trả về giá trị VND."""
    gia_tri = st.text_input(
        f"{nhan} ({MA_TIEN})",
        value=gia_tri_goi_y(mac_dinh_vnd),
        key=f"{khoa}_{MA_TIEN}",
        help="Ví dụ: 10000, 10.000 hoặc 1.234,50"
    )

    so = round(phan_tich_so(gia_tri), NGOAI_TE[MA_TIEN]["le"])

    if so <= 0:
        st.caption("Vui lòng nhập số tiền lớn hơn 0 nếu cần.")
        return 0

    so_vnd = so * TY_GIA
    them = ""
    if MA_TIEN != "VND":
        them = f" | ≈ {viet_so(so_vnd, 0)} ₫"

    st.markdown(
        f'<div class="money-box">'
        f'<div class="money-value">{dinh_dang_tien(so_vnd)}</div>'
        f'<div class="money-note">{tien_bang_chu(so_vnd)}{them}</div>'
        f'</div>',
        unsafe_allow_html=True
    )
    return so_vnd


def them_thang(ngay, so_thang):
    """Cộng tháng, tự điều chỉnh ngày cuối tháng."""
    vi_tri = ngay.month - 1 + int(so_thang)
    nam = ngay.year + vi_tri // 12
    thang = vi_tri % 12 + 1
    return date(nam, thang, min(ngay.day, monthrange(nam, thang)[1]))


def bang_du_lieu(du_lieu):
    if du_lieu:
        st.dataframe(du_lieu, use_container_width=True, hide_index=True)
    else:
        st.info("Chưa có dữ liệu.")


def doi_bang(du_lieu, cot_tien):
    """Quy đổi các cột tiền và ghi mã tiền vào tên cột."""
    return [
        {
            (f"{k} ({MA_TIEN})" if k in cot_tien else k):
            (viet_so(quy_doi(v), NGOAI_TE[MA_TIEN]["le"]) if k in cot_tien else v)
            for k, v in dong.items()
        }
        for dong in du_lieu
    ]


def ve_bieu_do(ten, du_lieu_vnd):
    st.line_chart(
        {f"{ten} ({MA_TIEN})": [quy_doi(v) for v in du_lieu_vnd]},
        color=MAU_BIEU_DO
    )


def tai_csv(ten_nut, du_lieu, ten_file):
    if not du_lieu:
        return
    output = io.StringIO()
    writer = csv.DictWriter(output, fieldnames=list(du_lieu[0].keys()))
    writer.writeheader()
    writer.writerows(du_lieu)
    st.download_button(
        ten_nut,
        data=output.getvalue().encode("utf-8-sig"),
        file_name=ten_file,
        mime="text/csv"
    )


def the_chi_so(danh_sach):
    for o, (nhan, gia_tri) in zip(st.columns(len(danh_sach)), danh_sach):
        o.metric(nhan, gia_tri)


# ============================================================
# 4. TÍNH TOÁN TIỀN GỬI CÓ KỲ HẠN
# ============================================================

def tinh_co_ky_han(tien_goc, lai_suat, ngay_bat_dau, so_thang,
                   cach_tra_lai, tan_suat):
    ngay_dao_han = them_thang(ngay_bat_dau, so_thang)
    lai_nam = lai_suat / 100
    tai_tuc = cach_tra_lai == "Tái tục cả gốc và lãi"
    hang_thang = cach_tra_lai == "Nhận lãi hàng tháng"

    so_du = float(tien_goc)
    tong_lai = 0
    lai_da_tra = 0
    bang_lich = []
    bieu_do = [so_du]

    if tai_tuc:
        khoang_thang = {"Hàng tháng": 1, "Hàng quý": 3,
                        "6 tháng một lần": 6, "Hàng năm": 12}[tan_suat]
    else:
        khoang_thang = 1

    ngay_hien_tai = ngay_bat_dau
    ky = 0

    while ngay_hien_tai < ngay_dao_han:
        # Tính mốc từ ngày gửi để không bị lệch ngày cuối tháng
        ky += 1
        ngay_tiep_theo = min(
            them_thang(ngay_bat_dau, ky * khoang_thang), ngay_dao_han
        )
        so_ngay = (ngay_tiep_theo - ngay_hien_tai).days
        so_du_dau_ky = so_du

        if tai_tuc:
            tien_lai = so_du * lai_nam * so_ngay / 365
            so_du += tien_lai
        else:
            tien_lai = tien_goc * lai_nam * so_ngay / 365
            if hang_thang:
                lai_da_tra += tien_lai

        tong_lai += tien_lai

        bang_lich.append({
            "Kỳ": ky,
            "Từ ngày": ngay_hien_tai.strftime("%d/%m/%Y"),
            "Đến ngày": ngay_tiep_theo.strftime("%d/%m/%Y"),
            "Số ngày": so_ngay,
            "Số dư đầu kỳ": so_du_dau_ky,
            "Tiền lãi": tien_lai,
            "Lãi đã trả": tien_lai if hang_thang else 0,
            "Số dư cuối kỳ": so_du
        })
        bieu_do.append(so_du)
        ngay_hien_tai = ngay_tiep_theo

    if tai_tuc:
        tien_dao_han = tong_nhan = so_du
        tong_lai = so_du - tien_goc
    elif hang_thang:
        tien_dao_han = tien_goc
        tong_nhan = tien_goc + lai_da_tra
    else:
        tien_dao_han = tong_nhan = tien_goc + tong_lai
        if bang_lich:
            bang_lich[-1]["Số dư cuối kỳ"] = tien_dao_han

    return {
        "tien_goc": tien_goc, "lai_suat": lai_suat, "so_thang": so_thang,
        "ngay_bat_dau": ngay_bat_dau, "ngay_dao_han": ngay_dao_han,
        "cach_tra_lai": cach_tra_lai, "tong_lai": tong_lai,
        "lai_da_tra": lai_da_tra, "tien_dao_han": tien_dao_han,
        "tong_nhan": tong_nhan, "bang_lich": bang_lich, "bieu_do": bieu_do
    }


# ============================================================
# 5. TÍNH TOÁN TIỀN GỬI KHÔNG KỲ HẠN
# ============================================================

def tinh_khong_ky_han(tien_goc, lai_suat, ngay_bat_dau, so_thang,
                      giao_dich, thay_doi_lai_suat):
    """
    Lãi tính trên số dư thực tế từng ngày, cơ sở actual/365.
    Giao dịch có hiệu lực đầu ngày.
    Lãi được cộng vào số dư cuối tháng hoặc ngày cuối mô phỏng.
    """
    ngay_ket_thuc = them_thang(ngay_bat_dau, so_thang)

    giao_dich_theo_ngay = {}
    for gd in giao_dich:
        giao_dich_theo_ngay.setdefault(gd["ngay"], []).append(gd)

    lai_theo_ngay = {x["ngay"]: x["lai_suat"] / 100 for x in thay_doi_lai_suat}

    so_du = float(tien_goc)
    lai_hien_tai = lai_suat / 100
    lai_tich_luy = 0
    tong_lai = 0
    lich_ngay = []
    bieu_do = [so_du]
    thang_th = {}
    ngay = ngay_bat_dau

    while ngay < ngay_ket_thuc:
        lai_hien_tai = lai_theo_ngay.get(ngay, lai_hien_tai)
        so_du_dau_ngay = so_du
        tien_gui = tien_rut = 0

        for gd in giao_dich_theo_ngay.get(ngay, []):
            so_tien = gd["so_tien"]
            if gd["loai"] == "Gửi tiền":
                so_du += so_tien
                tien_gui += so_tien
            else:
                if so_tien > so_du + 0.5:
                    raise ValueError(
                        "Số tiền rút vượt quá số dư vào ngày "
                        + ngay.strftime("%d/%m/%Y")
                    )
                so_du = max(so_du - so_tien, 0)
                tien_rut += so_tien

        lai_ngay = so_du * lai_hien_tai / 365
        lai_tich_luy += lai_ngay
        tong_lai += lai_ngay

        chot_lai = (
            ngay.day == monthrange(ngay.year, ngay.month)[1]
            or ngay == ngay_ket_thuc - timedelta(days=1)
        )
        da_cong = 0
        if chot_lai:
            da_cong = lai_tich_luy
            so_du += lai_tich_luy
            lai_tich_luy = 0
            bieu_do.append(so_du)

        t = thang_th.setdefault(
            ngay.strftime("%Y-%m"),
            {"gui": 0, "rut": 0, "lai": 0, "da_cong": 0, "so_du": 0}
        )
        t["gui"] += tien_gui
        t["rut"] += tien_rut
        t["lai"] += lai_ngay
        t["da_cong"] += da_cong
        t["so_du"] = so_du

        lich_ngay.append({
            "Ngày": ngay.strftime("%d/%m/%Y"),
            "Số dư đầu ngày": so_du_dau_ngay,
            "Tiền gửi": tien_gui,
            "Tiền rút": tien_rut,
            "Lãi trong ngày": lai_ngay,
            "Lãi được cộng": da_cong,
            "Số dư cuối ngày": so_du,
            "Lãi suất năm": f"{lai_hien_tai * 100:.2f}%"
        })
        ngay += timedelta(days=1)

    lich_thang = [{
        "Tháng": thang,
        "Tiền gửi": t["gui"],
        "Tiền rút": t["rut"],
        "Lãi phát sinh": t["lai"],
        "Lãi đã cộng": t["da_cong"],
        "Số dư cuối tháng": t["so_du"]
    } for thang, t in thang_th.items()]

    return {
        "tien_goc": tien_goc, "lai_suat": lai_suat,
        "ngay_bat_dau": ngay_bat_dau, "ngay_ket_thuc": ngay_ket_thuc,
        "so_thang": so_thang, "tong_lai": tong_lai, "so_du": so_du,
        "lich_ngay": lich_ngay, "lich_thang": lich_thang, "bieu_do": bieu_do
    }


# ============================================================
# 6. MÁY TÍNH MỤC TIÊU TIẾT KIỆM
# ============================================================

def tinh_muc_tieu(muc_tieu, hien_tai, gui_hang_thang, lai_suat):
    so_du = float(hien_tai)
    lai_thang = lai_suat / 100 / 12
    lich = []
    bieu_do = [so_du]
    thang = 0

    while so_du < muc_tieu and thang < 1200:
        if gui_hang_thang == 0 and so_du * lai_thang == 0:
            break
        tien_lai = so_du * lai_thang
        so_du += tien_lai + gui_hang_thang
        thang += 1
        lich.append({"Tháng": thang, "Tiền góp": gui_hang_thang,
                     "Tiền lãi": tien_lai, "Tổng số dư": so_du})
        bieu_do.append(so_du)

    return {"muc_tieu": muc_tieu, "hien_tai": hien_tai,
            "dat_muc_tieu": so_du >= muc_tieu, "so_thang": thang,
            "so_du": so_du, "lich": lich, "bieu_do": bieu_do}


# ============================================================
# 7. THANH ĐIỀU HƯỚNG
# ============================================================

with st.sidebar:
    st.markdown("## 💎 SAVORA")
    st.caption("NỀN TẢNG TIẾT KIỆM SỐ")
    st.divider()

    trang = st.radio("DANH MỤC", [
        "Tổng quan",
        "Tiết kiệm có kỳ hạn",
        "Tiết kiệm không kỳ hạn",
        "So sánh tiết kiệm",
        "Mục tiêu tiết kiệm",
        "Quy đổi ngoại tệ",
        "Báo cáo tài chính"
    ])
    st.divider()

    MA_TIEN = st.selectbox(
        "Loại tiền tệ",
        list(NGOAI_TE),
        format_func=lambda m: f"{m} - {NGOAI_TE[m]['ten']}",
        key="ma_tien"
    )

    if MA_TIEN != "VND":
        TY_GIA = st.number_input(
            f"Tỷ giá: 1 {MA_TIEN} = ? VND",
            min_value=0.01,
            value=st.session_state.ty_gia[MA_TIEN],
            step=1.0,
            key=f"ty_gia_{MA_TIEN}"
        )
        st.session_state.ty_gia[MA_TIEN] = TY_GIA
        st.caption("Tỷ giá mẫu, không cập nhật tự động.")

    st.divider()
    st.caption("Phiên bản SAVORA 4.2")

if MA_TIEN != "VND":
    st.warning(
        f"Đang hiển thị theo {MA_TIEN}. Lãi suất mẫu trong app là mô phỏng "
        "theo VND; thực tế tiền gửi USD tại Việt Nam có lãi suất 0%/năm."
    )


# ============================================================
# 8. TỔNG QUAN
# ============================================================

if trang == "Tổng quan":

    st.markdown("""
    <div class="hero">
        <h2>Chào mừng đến với SAVORA!</h2>
        <p>Quản lý tiền gửi, theo dõi lãi suất và xây dựng kế hoạch tài chính.</p>
    </div>
    """, unsafe_allow_html=True)

    ckh = st.session_state.ket_qua_co_ky_han
    kkh = st.session_state.ket_qua_khong_ky_han
    du_ckh = ckh["tong_nhan"] if ckh else 0
    du_kkh = kkh["so_du"] if kkh else 0
    tong_lai = (ckh["tong_lai"] if ckh else 0) + (kkh["tong_lai"] if kkh else 0)

    st.subheader("Tổng quan tài chính")
    the_chi_so([
        ("Tổng tiền tiết kiệm", dinh_dang_tien(du_ckh + du_kkh)),
        ("Tổng tiền lãi", dinh_dang_tien(tong_lai)),
        ("Sản phẩm đang mô phỏng", str(int(bool(ckh)) + int(bool(kkh))))
    ])

    a, b = st.columns(2)
    with a:
        st.markdown(
            '<div class="bank-card"><div class="bank-card-title">'
            '🔒 Tiết kiệm có kỳ hạn</div><p>Gửi trong thời gian xác định, '
            'lãi suất cố định.</p></div>', unsafe_allow_html=True)
        st.metric("Số dư có kỳ hạn", dinh_dang_tien(du_ckh))
    with b:
        st.markdown(
            '<div class="bank-card"><div class="bank-card-title">'
            '💧 Tiết kiệm không kỳ hạn</div><p>Gửi và rút linh hoạt, '
            'lãi tính theo ngày.</p></div>', unsafe_allow_html=True)
        st.metric("Số dư không kỳ hạn", dinh_dang_tien(du_kkh))

    st.divider()
    st.subheader("Lịch sử giao dịch gần đây")

    if st.session_state.giao_dich:
        moi_nhat = sorted(st.session_state.giao_dich,
                          key=lambda x: x["ngay"], reverse=True)[:8]
        bang_du_lieu([{
            "Ngày giao dịch": gd["ngay"].strftime("%d/%m/%Y"),
            "Loại giao dịch": gd["loai"],
            "Số tiền": dinh_dang_tien(gd["so_tien"])
        } for gd in moi_nhat])
    else:
        st.info("Bạn chưa có giao dịch nào.")


# ============================================================
# 9. TIẾT KIỆM CÓ KỲ HẠN
# ============================================================

elif trang == "Tiết kiệm có kỳ hạn":

    st.title("Tiết kiệm có kỳ hạn")
    st.info("Lãi suất mẫu chỉ phục vụ mô phỏng, không cập nhật từ ngân hàng.")

    trai, phai = st.columns([1, 1.1])

    with trai:
        st.subheader("Thông tin khoản tiền gửi")
        tien_goc = nhap_tien("Số tiền muốn gửi", 100_000_000, "ckh_goc")
        ngay_gui = st.date_input("Ngày gửi tiền", value=date.today(),
                                 key="ckh_ngay")
        ky_han = st.selectbox("Kỳ hạn gửi", list(LAI_SUAT_MAU),
                              format_func=lambda x: f"{x} tháng")
        lai_suat = st.number_input(
            "Lãi suất năm (%)", min_value=0.0, max_value=100.0,
            value=float(LAI_SUAT_MAU[ky_han]), step=0.1)
        cach_tra_lai = st.selectbox("Hình thức nhận lãi", [
            "Nhận lãi cuối kỳ", "Nhận lãi hàng tháng",
            "Tái tục cả gốc và lãi"])
        tan_suat = st.selectbox(
            "Tần suất tái đầu tư",
            ["Hàng tháng", "Hàng quý", "6 tháng một lần", "Hàng năm"],
            disabled=cach_tra_lai != "Tái tục cả gốc và lãi")
        tinh_toan = st.button("Tính toán khoản tiết kiệm", type="primary",
                              use_container_width=True)

    with phai:
        st.subheader("Bảng lãi suất tham khảo")
        bang_du_lieu([{"Kỳ hạn": f"{k} tháng", "Lãi suất năm": f"{v:.2f}%"}
                      for k, v in LAI_SUAT_MAU.items()])

    if tinh_toan:
        if tien_goc <= 0:
            st.error("Số tiền gửi phải lớn hơn 0.")
        else:
            st.session_state.ket_qua_co_ky_han = tinh_co_ky_han(
                tien_goc, lai_suat, ngay_gui, ky_han, cach_tra_lai, tan_suat)

    kq = st.session_state.ket_qua_co_ky_han

    if kq:
        st.divider()
        st.subheader("Kết quả khoản tiết kiệm")
        the_chi_so([
            ("Tiền gốc", dinh_dang_tien(kq["tien_goc"])),
            ("Tổng tiền lãi", dinh_dang_tien(kq["tong_lai"])),
            ("Nhận khi đáo hạn", dinh_dang_tien(kq["tien_dao_han"])),
            ("Tổng giá trị nhận", dinh_dang_tien(kq["tong_nhan"]))
        ])
        st.success("Ngày đáo hạn: " + kq["ngay_dao_han"].strftime("%d/%m/%Y"))

        if kq["cach_tra_lai"] == "Nhận lãi hàng tháng":
            st.info("Tổng lãi nhận định kỳ: " + dinh_dang_tien(kq["lai_da_tra"]))

        st.subheader("Biểu đồ tăng trưởng tài sản")
        ve_bieu_do("Giá trị", kq["bieu_do"])

        st.subheader("Lịch tính lãi chi tiết")
        bang_du_lieu(doi_bang(
            kq["bang_lich"],
            ["Số dư đầu kỳ", "Tiền lãi", "Lãi đã trả", "Số dư cuối kỳ"]))

        st.divider()
        st.subheader("Mô phỏng rút tiền trước hạn")
        a, b = st.columns(2)
        with a:
            ngay_rut = st.date_input(
                "Ngày muốn rút tiền",
                value=min(kq["ngay_bat_dau"] + timedelta(days=30),
                          kq["ngay_dao_han"]),
                min_value=kq["ngay_bat_dau"],
                max_value=kq["ngay_dao_han"])
        with b:
            lai_rut = st.number_input(
                "Lãi suất rút trước hạn (%/năm)",
                min_value=0.0, max_value=100.0, value=0.1, step=0.05)

        so_ngay = (ngay_rut - kq["ngay_bat_dau"]).days
        lai_nhan = kq["tien_goc"] * lai_rut / 100 * so_ngay / 365
        the_chi_so([
            ("Số ngày đã gửi", str(so_ngay)),
            ("Lãi ước tính", dinh_dang_tien(lai_nhan)),
            ("Tổng tiền ước tính", dinh_dang_tien(kq["tien_goc"] + lai_nhan))
        ])
        st.warning("Quy định thực tế tùy thuộc hợp đồng của ngân hàng.")


# ============================================================
# 10. TIẾT KIỆM KHÔNG KỲ HẠN
# ============================================================

elif trang == "Tiết kiệm không kỳ hạn":

    st.title("Tiết kiệm không kỳ hạn")
    st.info("Lãi tính theo số dư mỗi ngày (365 ngày/năm), cộng vào cuối tháng.")

    a, b = st.columns(2)
    with a:
        tien_goc = nhap_tien("Số tiền ban đầu", 50_000_000, "kkh_goc")
        ngay_gui = st.date_input("Ngày bắt đầu", value=date.today(),
                                 key="kkh_ngay")
    with b:
        lai_suat = st.number_input("Lãi suất năm (%)", min_value=0.0,
                                   max_value=100.0, value=0.5, step=0.05)
        so_thang = st.number_input("Thời gian mô phỏng (tháng)",
                                   min_value=1, max_value=120, value=12)

    ngay_ket_thuc = them_thang(ngay_gui, int(so_thang))

    st.divider()
    st.subheader("Quản lý giao dịch")

    with st.form("form_giao_dich", clear_on_submit=True):
        c1, c2, c3 = st.columns(3)
        with c1:
            ngay_gd = st.date_input("Ngày giao dịch", value=ngay_gui)
        with c2:
            loai_gd = st.selectbox("Loại giao dịch", ["Gửi tiền", "Rút tiền"])
        with c3:
            chuoi_tien = st.text_input(
                f"Số tiền giao dịch ({MA_TIEN})",
                value=gia_tri_goi_y(1_000_000),
                key=f"gd_tien_{MA_TIEN}")

        if st.form_submit_button("Thêm giao dịch"):
            so_vnd = round(phan_tich_so(chuoi_tien),
                           NGOAI_TE[MA_TIEN]["le"]) * TY_GIA
            if not ngay_gui <= ngay_gd < ngay_ket_thuc:
                st.error("Ngày giao dịch nằm ngoài thời gian mô phỏng.")
            elif so_vnd <= 0:
                st.error("Số tiền giao dịch phải lớn hơn 0.")
            else:
                st.session_state.giao_dich.append(
                    {"ngay": ngay_gd, "loai": loai_gd, "so_tien": so_vnd})
                st.session_state.ket_qua_khong_ky_han = None
                st.success(f"Đã thêm: {loai_gd} {dinh_dang_tien(so_vnd)}")

    if st.session_state.giao_dich:
        bang_du_lieu([{
            "Ngày": gd["ngay"].strftime("%d/%m/%Y"),
            "Loại giao dịch": gd["loai"],
            "Số tiền": dinh_dang_tien(gd["so_tien"])
        } for gd in sorted(st.session_state.giao_dich,
                           key=lambda x: x["ngay"])])

        if st.button("Xóa toàn bộ giao dịch"):
            st.session_state.giao_dich = []
            st.session_state.ket_qua_khong_ky_han = None
            st.rerun()

    st.divider()
    st.subheader("Điều chỉnh lãi suất")

    with st.form("form_doi_lai_suat", clear_on_submit=True):
        c1, c2 = st.columns(2)
        with c1:
            ngay_ap_dung = st.date_input(
                "Ngày bắt đầu áp dụng",
                value=min(ngay_gui + timedelta(days=30),
                          ngay_ket_thuc - timedelta(days=1)))
        with c2:
            lai_moi = st.number_input(
                "Lãi suất mới (%/năm)", min_value=0.0, max_value=100.0,
                value=0.75, step=0.05)

        if st.form_submit_button("Thêm thay đổi lãi suất"):
            if not ngay_gui <= ngay_ap_dung < ngay_ket_thuc:
                st.error("Ngày áp dụng nằm ngoài thời gian mô phỏng.")
            else:
                st.session_state.thay_doi_lai_suat.append(
                    {"ngay": ngay_ap_dung, "lai_suat": lai_moi})
                st.session_state.ket_qua_khong_ky_han = None
                st.success("Đã thêm thay đổi lãi suất.")

    if st.session_state.thay_doi_lai_suat:
        bang_du_lieu([{
            "Ngày hiệu lực": x["ngay"].strftime("%d/%m/%Y"),
            "Lãi suất mới": f'{x["lai_suat"]:.2f}%'
        } for x in sorted(st.session_state.thay_doi_lai_suat,
                          key=lambda x: x["ngay"])])

        if st.button("Xóa toàn bộ thay đổi lãi suất"):
            st.session_state.thay_doi_lai_suat = []
            st.session_state.ket_qua_khong_ky_han = None
            st.rerun()

    st.divider()

    if st.button("Tính toán tiền gửi không kỳ hạn", type="primary",
                 use_container_width=True):
        try:
            st.session_state.ket_qua_khong_ky_han = tinh_khong_ky_han(
                tien_goc, lai_suat, ngay_gui, int(so_thang),
                st.session_state.giao_dich,
                st.session_state.thay_doi_lai_suat)
        except ValueError as loi:
            st.session_state.ket_qua_khong_ky_han = None
            st.error(str(loi))

    kq = st.session_state.ket_qua_khong_ky_han

    if kq:
        st.subheader("Kết quả tiết kiệm")
        the_chi_so([
            ("Tiền gốc ban đầu", dinh_dang_tien(kq["tien_goc"])),
            ("Tổng tiền lãi", dinh_dang_tien(kq["tong_lai"])),
            ("Số dư cuối kỳ", dinh_dang_tien(kq["so_du"]))
        ])
        st.subheader("Biểu đồ biến động số dư")
        ve_bieu_do("Số dư", kq["bieu_do"])

        st.subheader("Bảng tổng hợp lãi theo tháng")
        bang_du_lieu(doi_bang(kq["lich_thang"], [
            "Tiền gửi", "Tiền rút", "Lãi phát sinh",
            "Lãi đã cộng", "Số dư cuối tháng"]))

        with st.expander("Xem chi tiết từng ngày"):
            bang_du_lieu(doi_bang(kq["lich_ngay"], [
                "Số dư đầu ngày", "Tiền gửi", "Tiền rút",
                "Lãi trong ngày", "Lãi được cộng", "Số dư cuối ngày"]))


# ============================================================
# 11. SO SÁNH TIẾT KIỆM
# ============================================================

elif trang == "So sánh tiết kiệm":

    st.title("So sánh tiết kiệm")
    a, b = st.columns(2)
    with a:
        tien_goc = nhap_tien("Số tiền đầu tư", 100_000_000, "ss_goc")
        so_thang = st.selectbox("Thời gian gửi", [3, 6, 9, 12, 18, 24, 36],
                                index=3, format_func=lambda x: f"{x} tháng")
    with b:
        lai_ckh = st.number_input("Lãi suất có kỳ hạn (%/năm)",
                                  min_value=0.0, max_value=100.0, value=5.5)
        lai_kkh = st.number_input("Lãi suất không kỳ hạn (%/năm)",
                                  min_value=0.0, max_value=100.0, value=0.5)

    if st.button("So sánh hai sản phẩm", type="primary"):
        st.session_state.ket_qua_so_sanh = {
            "goc": tien_goc,
            "ckh": tinh_co_ky_han(tien_goc, lai_ckh, date.today(), so_thang,
                                  "Nhận lãi cuối kỳ", "Hàng tháng"),
            "kkh": tinh_khong_ky_han(tien_goc, lai_kkh, date.today(),
                                     so_thang, [], [])
        }

    ss = st.session_state.ket_qua_so_sanh

    if ss:
        bang_du_lieu([
            {"Sản phẩm": ten,
             "Tiền gốc": dinh_dang_tien(ss["goc"]),
             "Tiền lãi": dinh_dang_tien(kq["tong_lai"]),
             "Tổng giá trị": dinh_dang_tien(kq[khoa])}
            for ten, kq, khoa in [
                ("Tiết kiệm có kỳ hạn", ss["ckh"], "tong_nhan"),
                ("Tiết kiệm không kỳ hạn", ss["kkh"], "so_du")]
        ])
        chenh = ss["ckh"]["tong_nhan"] - ss["kkh"]["so_du"]
        if chenh > 0:
            st.success("Gửi có kỳ hạn cao hơn " + dinh_dang_tien(chenh) + ".")
        elif chenh < 0:
            st.info("Gửi không kỳ hạn cao hơn " + dinh_dang_tien(-chenh) + ".")
        else:
            st.info("Hai phương án có giá trị tương đương.")

    st.divider()
    st.subheader("So sánh lãi đơn và lãi kép")
    a, b = st.columns(2)
    with a:
        goc = nhap_tien("Số tiền gốc", 100_000_000, "ss_lai_goc")
        lai_nam = st.number_input("Lãi suất năm (%)", min_value=0.0,
                                  max_value=100.0, value=6.0)
    with b:
        so_nam = st.number_input("Thời gian đầu tư (năm)", min_value=0.1,
                                 max_value=100.0, value=5.0)
        tan_suat = st.selectbox(
            "Tần suất nhập lãi", [12, 4, 2, 1],
            format_func=lambda x: {12: "Hàng tháng", 4: "Hàng quý",
                                   2: "6 tháng một lần", 1: "Hàng năm"}[x])

    lai_don = goc * lai_nam / 100 * so_nam
    lai_kep = goc * (1 + lai_nam / 100 / tan_suat) ** (tan_suat * so_nam) - goc
    the_chi_so([
        ("Tiền lãi đơn", dinh_dang_tien(lai_don)),
        ("Tiền lãi kép", dinh_dang_tien(lai_kep)),
        ("Chênh lệch", dinh_dang_tien(lai_kep - lai_don))
    ])


# ============================================================
# 12. MỤC TIÊU TIẾT KIỆM
# ============================================================

elif trang == "Mục tiêu tiết kiệm":

    st.title("Mục tiêu tiết kiệm")
    a, b = st.columns(2)
    with a:
        muc_tieu = nhap_tien("Số tiền mục tiêu", 200_000_000, "mt_tien")
        hien_tai = nhap_tien("Số tiền đang có", 50_000_000, "mt_hien_tai")
    with b:
        hang_thang = nhap_tien("Tiết kiệm mỗi tháng", 5_000_000, "mt_thang")
        lai_suat = st.number_input("Lợi suất kỳ vọng (%/năm)", min_value=0.0,
                                   max_value=100.0, value=5.0, step=0.1)

    if st.button("Tính kế hoạch tiết kiệm", type="primary"):
        if muc_tieu <= 0:
            st.error("Mục tiêu phải lớn hơn 0.")
        else:
            st.session_state.ket_qua_muc_tieu = tinh_muc_tieu(
                muc_tieu, hien_tai, hang_thang, lai_suat)

    kq = st.session_state.ket_qua_muc_tieu

    if kq:
        st.divider()
        if kq["hien_tai"] >= kq["muc_tieu"]:
            st.success("Bạn đã đạt mục tiêu tiết kiệm!")
        elif kq["dat_muc_tieu"]:
            st.success(f"Dự kiến đạt mục tiêu sau {kq['so_thang']} tháng.")
        else:
            st.warning("Chưa thể đạt mục tiêu với kế hoạch này.")

        the_chi_so([
            ("Mục tiêu", dinh_dang_tien(kq["muc_tieu"])),
            ("Số dư dự kiến", dinh_dang_tien(kq["so_du"])),
            ("Thời gian dự kiến", f"{kq['so_thang']} tháng")
        ])
        st.write("Tiến độ hiện tại")
        st.progress(min(kq["hien_tai"] / kq["muc_tieu"], 1.0))
        ve_bieu_do("Dự kiến tích lũy", kq["bieu_do"])

        st.subheader("Kế hoạch từng tháng")
        bang_du_lieu(doi_bang(kq["lich"],
                              ["Tiền góp", "Tiền lãi", "Tổng số dư"]))


# ============================================================
# 13. QUY ĐỔI NGOẠI TỆ
# ============================================================

elif trang == "Quy đổi ngoại tệ":

    st.title("Quy đổi ngoại tệ")
    st.caption("Dùng tỷ giá mẫu hoặc tỷ giá bạn đã sửa ở thanh bên.")

    bang_ty_gia = st.session_state.ty_gia

    a, b, c = st.columns(3)
    with a:
        chuoi = st.text_input("Số tiền", value="100")
    with b:
        tu = st.selectbox("Từ", list(NGOAI_TE), index=1)
    with c:
        sang = st.selectbox("Sang", list(NGOAI_TE), index=0)

    so = phan_tich_so(chuoi)
    ket_qua = so * bang_ty_gia[tu] / bang_ty_gia[sang]
    st.metric(
        f"{viet_so(so, NGOAI_TE[tu]['le'])} {tu} bằng",
        f"{viet_so(ket_qua, NGOAI_TE[sang]['le'])} {sang}")

    st.subheader("Bảng tỷ giá đang dùng")
    bang_du_lieu([{
        "Mã": m,
        "Tên": NGOAI_TE[m]["ten"],
        "VND cho 1 đơn vị": viet_so(bang_ty_gia[m], 2)
    } for m in NGOAI_TE if m != "VND"])


# ============================================================
# 14. BÁO CÁO TÀI CHÍNH
# ============================================================

elif trang == "Báo cáo tài chính":

    st.title("Báo cáo tài chính")
    bao_cao = []

    for ten, kq, khoa_tong, khoa_cuoi in [
        ("Tiết kiệm có kỳ hạn", st.session_state.ket_qua_co_ky_han,
         "tong_nhan", "ngay_dao_han"),
        ("Tiết kiệm không kỳ hạn", st.session_state.ket_qua_khong_ky_han,
         "so_du", "ngay_ket_thuc"),
    ]:
        if kq:
            cuoi = kq[khoa_cuoi]
            if khoa_cuoi == "ngay_ket_thuc":
                cuoi -= timedelta(days=1)
            bao_cao.append({
                "Sản phẩm": ten,
                "Tiền gốc": kq["tien_goc"],
                "Tiền lãi": kq["tong_lai"],
                "Tổng giá trị": kq[khoa_tong],
                "Ngày bắt đầu": kq["ngay_bat_dau"].isoformat(),
                "Ngày kết thúc": cuoi.isoformat()
            })

    if bao_cao:
        bang = doi_bang(bao_cao, ["Tiền gốc", "Tiền lãi", "Tổng giá trị"])
        bang_du_lieu(bang)
        tai_csv("Tải báo cáo CSV", bang, f"savora_bao_cao_{MA_TIEN}.csv")
    else:
        st.info("Chưa có kết quả mô phỏng để tạo báo cáo.")

    st.divider()
    st.subheader("Lịch sử giao dịch")

    if st.session_state.giao_dich:
        ds = doi_bang([{
            "Ngày": gd["ngay"].strftime("%d/%m/%Y"),
            "Loại giao dịch": gd["loai"],
            "Số tiền": gd["so_tien"]
        } for gd in sorted(st.session_state.giao_dich,
                           key=lambda x: x["ngay"], reverse=True)], ["Số tiền"])
        bang_du_lieu(ds)
        tai_csv("Tải lịch sử giao dịch", ds, f"savora_giao_dich_{MA_TIEN}.csv")
    else:
        st.caption("Chưa có giao dịch nào.")

    st.divider()
    st.subheader("Lịch sử thay đổi lãi suất")

    if st.session_state.thay_doi_lai_suat:
        ds_lai = [{
            "Ngày hiệu lực": x["ngay"].strftime("%d/%m/%Y"),
            "Lãi suất mới": x["lai_suat"]
        } for x in sorted(st.session_state.thay_doi_lai_suat,
                          key=lambda x: x["ngay"])]
        bang_du_lieu(ds_lai)
        tai_csv("Tải lịch sử lãi suất", ds_lai, "savora_lai_suat.csv")
    else:
        st.caption("Chưa có thay đổi lãi suất.")


# ============================================================
# 15. CHÂN TRANG
# ============================================================

st.divider()
st.caption(
    "💎 SAVORA 4.2 | Mô phỏng tài chính phục vụ học tập. "
    "SAVORA không phải ngân hàng và không thực hiện giao dịch tiền thật."
)
