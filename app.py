
import streamlit as st
import csv
import io
from datetime import date, timedelta
from calendar import monthrange

# ============================================================
# SAVORA 4.0 | ỨNG DỤNG QUẢN LÝ TIỀN GỬI TIẾT KIỆM
# Chỉ sử dụng Streamlit và thư viện có sẵn của Python
# ============================================================

st.set_page_config(
    page_title="SAVORA | Ngân hàng số",
    page_icon="💎",
    layout="wide",
    initial_sidebar_state="expanded"
)

# ============================================================
# 1. GIAO DIỆN
# ============================================================


st.markdown("""
<style>
/* ===================================
   SAVORA 4.1 - HIGH CONTRAST LIGHT UI
=================================== */

:root {
    color-scheme: light !important;
}

.stApp,
[data-testid="stAppViewContainer"],
[data-testid="stMain"],
[data-testid="stMainBlockContainer"] {
    background: #F3F6FA !important;
    color: #172B4D !important;
}

.block-container {
    max-width: 1450px;
    padding-top: 1.5rem;
    padding-bottom: 3rem;
}

/* Toàn bộ chữ trong nội dung chính */
[data-testid="stMain"] p,
[data-testid="stMain"] span,
[data-testid="stMain"] label,
[data-testid="stMain"] li,
[data-testid="stMain"] div,
[data-testid="stMain"] strong {
    color: #243B53;
}

/* Tiêu đề */
h1, h2, h3, h4,
[data-testid="stHeader"] {
    color: #102A43 !important;
    font-weight: 750 !important;
}

/* Chữ mô tả */
[data-testid="stCaptionContainer"],
[data-testid="stCaptionContainer"] *,
small {
    color: #52677D !important;
}

/* Sidebar */
[data-testid="stSidebar"] {
    background: #102A43 !important;
    border-right: 1px solid #0B2033;
}

[data-testid="stSidebar"] * {
    color: #FFFFFF !important;
}

[data-testid="stSidebar"] [data-testid="stCaptionContainer"] * {
    color: #D5E1EB !important;
}

/* Radio menu */
[data-testid="stRadio"] label,
[data-testid="stRadio"] p {
    color: #FFFFFF !important;
}

/* Thẻ số liệu */
[data-testid="stMetric"] {
    background: #FFFFFF !important;
    border: 1px solid #D7E2EC !important;
    border-radius: 16px !important;
    padding: 19px !important;
    box-shadow: 0 3px 12px rgba(16,42,67,0.05);
}

[data-testid="stMetricLabel"],
[data-testid="stMetricLabel"] *,
[data-testid="stMetricDelta"] {
    color: #52677D !important;
}

[data-testid="stMetricValue"],
[data-testid="stMetricValue"] * {
    color: #102A43 !important;
    font-weight: 800 !important;
}

/* Ô nhập liệu */
.stTextInput input,
.stNumberInput input,
.stDateInput input,
[data-baseweb="select"] input {
    background: #FFFFFF !important;
    color: #102A43 !important;
    -webkit-text-fill-color: #102A43 !important;
    border: 1px solid #AFC1D2 !important;
    border-radius: 10px !important;
}

/* Dropdown */
[data-baseweb="select"] > div {
    background: #FFFFFF !important;
    color: #102A43 !important;
    border-color: #AFC1D2 !important;
}

[data-baseweb="select"] span {
    color: #102A43 !important;
}

[data-baseweb="popover"],
[data-baseweb="menu"],
[data-baseweb="listbox"] {
    background: #FFFFFF !important;
}

[data-baseweb="menu"] *,
[data-baseweb="listbox"] * {
    color: #102A43 !important;
}

/* Nút */
.stButton button,
.stDownloadButton button,
button[kind="primary"] {
    background: #087F6A !important;
    color: #FFFFFF !important;
    border: 1px solid #087F6A !important;
    border-radius: 10px !important;
    font-weight: 750 !important;
    min-height: 42px;
}

.stButton button *,
.stDownloadButton button * {
    color: #FFFFFF !important;
}

.stButton button:hover,
.stDownloadButton button:hover {
    background: #066653 !important;
    border-color: #066653 !important;
}

/* Thông báo: sửa lỗi thanh nền đen */
[data-testid="stAlert"] {
    background: #EAF2FA !important;
    border: 1px solid #C6D8E8 !important;
    border-radius: 12px !important;
    color: #173B5E !important;
}

[data-testid="stAlert"] *,
[data-testid="stAlert"] p,
[data-testid="stAlert"] div {
    color: #173B5E !important;
}

/* Thông báo thành công */
[data-testid="stAlert"][kind="success"] {
    background: #E8F6EF !important;
    border-color: #A9DCC1 !important;
}

/* Thông báo cảnh báo */
[data-testid="stAlert"][kind="warning"] {
    background: #FFF5E5 !important;
    border-color: #F1D39A !important;
}

/* Bảng dữ liệu */
[data-testid="stDataFrame"],
[data-testid="stTable"] {
    background: #FFFFFF !important;
    border: 1px solid #D7E2EC !important;
    border-radius: 12px !important;
    overflow: hidden;
}

/* Form */
[data-testid="stForm"] {
    background: #FFFFFF !important;
    border: 1px solid #D7E2EC !important;
    border-radius: 14px !important;
    padding: 15px !important;
}

/* Thanh mở rộng */
[data-testid="stExpander"] {
    background: #FFFFFF !important;
    border: 1px solid #D7E2EC !important;
    border-radius: 12px !important;
}

[data-testid="stExpander"] summary,
[data-testid="stExpander"] summary * {
    color: #102A43 !important;
}

/* Thanh tiến độ */
[data-testid="stProgress"] > div {
    background: #DCE8E5 !important;
}

[data-testid="stProgress"] > div > div {
    background: #087F6A !important;
}

/* Đường phân cách */
hr {
    border-color: #D7E2EC !important;
}

/* Banner */
.hero {
    background: linear-gradient(120deg, #102A43, #176B70);
    padding: 30px;
    border-radius: 19px;
    margin-bottom: 22px;
}

.hero h2 {
    color: #FFFFFF !important;
}

.hero p {
    color: #F0F7FA !important;
}

.hero small {
    color: #D5E8ED !important;
}

/* Thẻ nội dung */
.bank-card {
    background: #FFFFFF !important;
    border: 1px solid #D7E2EC;
    border-radius: 16px;
    padding: 20px;
    margin-bottom: 12px;
    box-shadow: 0 3px 12px rgba(16,42,67,0.04);
}

.bank-card-title {
    font-size: 16px;
    font-weight: 750;
    color: #102A43 !important;
}

.bank-card-description {
    font-size: 13px;
    color: #52677D !important;
}

/* Thẻ tài khoản */
.account-card {
    background: linear-gradient(120deg, #102A43, #176B70);
    border-radius: 18px;
    padding: 24px;
    color: #FFFFFF !important;
}

.account-card * {
    color: #FFFFFF !important;
}

.account-label {
    color: #D5E8ED !important;
    font-size: 12px;
}

</style>
""", unsafe_allow_html=True)

# ============================================================
# 2. DỮ LIỆU MẶC ĐỊNH
# ============================================================

LAI_SUAT_MAU = {
    1: 2.0,
    2: 2.5,
    3: 3.5,
    6: 4.5,
    9: 4.8,
    12: 5.5,
    18: 5.6,
    24: 5.8,
    36: 5.9
}

TRANG_THAI_MAC_DINH = {
    "giao_dich": [],
    "thay_doi_lai_suat": [],
    "ket_qua_co_ky_han": None,
    "ket_qua_khong_ky_han": None,
    "ket_qua_so_sanh": None,
    "ket_qua_muc_tieu": None
}

for khoa, gia_tri in TRANG_THAI_MAC_DINH.items():
    if khoa not in st.session_state:
        st.session_state[khoa] = gia_tri


# ============================================================
# 3. HÀM HỖ TRỢ
# ============================================================

def dinh_dang_tien(so_tien):
    """Hiển thị tiền theo định dạng Việt Nam."""
    return f"{so_tien:,.0f}".replace(",", ".") + " ₫"


def doc_nhom_so(n):
    """Đọc một nhóm số có tối đa ba chữ số."""
    chu_so = [
        "không", "một", "hai", "ba", "bốn",
        "năm", "sáu", "bảy", "tám", "chín"
    ]

    tram = n // 100
    chuc = (n % 100) // 10
    don_vi = n % 10

    ket_qua = []

    if tram > 0:
        ket_qua.append(chu_so[tram] + " trăm")
    elif chuc > 0 or don_vi > 0:
        ket_qua.append("không trăm")

    if chuc > 1:
        ket_qua.append(chu_so[chuc] + " mươi")
        if don_vi == 1:
            ket_qua.append("mốt")
        elif don_vi == 5:
            ket_qua.append("lăm")
        elif don_vi > 0:
            ket_qua.append(chu_so[don_vi])

    elif chuc == 1:
        ket_qua.append("mười")
        if don_vi == 5:
            ket_qua.append("lăm")
        elif don_vi > 0:
            ket_qua.append(chu_so[don_vi])

    elif don_vi > 0:
        if tram > 0:
            ket_qua.append("lẻ")
        ket_qua.append(chu_so[don_vi])

    return " ".join(ket_qua)


def tien_bang_chu(so_tien):
    """Đọc số tiền thành chữ tiếng Việt."""
    so_tien = int(round(so_tien))

    if so_tien == 0:
        return "Không đồng"

    if so_tien < 0:
        return "Âm " + tien_bang_chu(abs(so_tien)).lower()

    ten_nhom = [
        "", "nghìn", "triệu", "tỷ",
        "nghìn tỷ", "triệu tỷ"
    ]

    cac_nhom = []
    while so_tien > 0:
        cac_nhom.append(so_tien % 1000)
        so_tien //= 1000

    if len(cac_nhom) > len(ten_nhom):
        return "Số tiền quá lớn để đọc bằng chữ"

    cac_nhom = list(reversed(cac_nhom))
    ket_qua = []

    for i, nhom in enumerate(cac_nhom):
        if nhom == 0:
            continue

        vi_tri = len(cac_nhom) - i - 1
        chu = doc_nhom_so(nhom)

        if ten_nhom[vi_tri]:
            chu += " " + ten_nhom[vi_tri]

        ket_qua.append(chu)

    return " ".join(ket_qua).capitalize() + " đồng"


def nhap_tien(nhan, gia_tri_mac_dinh, khoa, buoc=10000):
    """
    Nhập tiền bằng text để có thể gõ 10000.
    Hiển thị ngay 10.000 VND và cách đọc bằng chữ.
    """
    gia_tri = st.text_input(
        nhan,
        value=str(int(gia_tri_mac_dinh)),
        key=khoa,
        help="Bạn có thể nhập 10000 hoặc 10.000. SAVORA sẽ tự định dạng."
    )

    chuoi_so = "".join(ch for ch in gia_tri if ch.isdigit())

    if not chuoi_so:
        st.caption("Vui lòng nhập số tiền hợp lệ.")
        return 0

    so_tien = int(chuoi_so)

    st.markdown(
        f"""
        <div style="
            background:#E8F5F1;
            border:1px solid #B9DED2;
            padding:10px 13px;
            border-radius:9px;
            margin-top:-5px;
            margin-bottom:12px;
        ">
            <div style="font-size:12px;color:#42665C;">
                Số tiền bạn đã nhập
            </div>
            <div style="font-size:18px;font-weight:800;color:#087F6A;">
                {dinh_dang_tien(so_tien)}
            </div>
            <div style="font-size:12px;color:#42665C;">
                {tien_bang_chu(so_tien)}
            </div>
        </div>
        """,
        unsafe_allow_html=True
    )

    return so_tien


def them_thang(ngay, so_thang):
    """Cộng tháng, tự điều chỉnh ngày cuối tháng."""
    vi_tri = ngay.month - 1 + int(so_thang)
    nam = ngay.year + vi_tri // 12
    thang = vi_tri % 12 + 1
    ngay_trong_thang = min(
        ngay.day,
        monthrange(nam, thang)[1]
    )
    return date(nam, thang, ngay_trong_thang)


def bang_du_lieu(du_lieu):
    if du_lieu:
        st.dataframe(
            du_lieu,
            use_container_width=True,
            hide_index=True
        )
    else:
        st.info("Chưa có dữ liệu.")


def tai_csv(ten_nut, du_lieu, ten_file):
    if not du_lieu:
        return

    output = io.StringIO()
    writer = csv.DictWriter(
        output,
        fieldnames=list(du_lieu[0].keys())
    )
    writer.writeheader()
    writer.writerows(du_lieu)

    st.download_button(
        ten_nut,
        data=output.getvalue().encode("utf-8-sig"),
        file_name=ten_file,
        mime="text/csv"
    )


def the_chi_so(danh_sach):
    cot = st.columns(len(danh_sach))

    for o, thong_tin in zip(cot, danh_sach):
        with o:
            st.metric(
                thong_tin[0],
                thong_tin[1],
                thong_tin[2] if len(thong_tin) > 2 else None
            )


# ============================================================
# 4. TÍNH TOÁN TIỀN GỬI CÓ KỲ HẠN
# ============================================================

def tinh_co_ky_han(
    tien_goc,
    lai_suat,
    ngay_bat_dau,
    so_thang,
    cach_tra_lai,
    tan_suat
):
    ngay_dao_han = them_thang(ngay_bat_dau, so_thang)
    lai_nam = lai_suat / 100

    so_du = float(tien_goc)
    tong_lai = 0
    lai_da_tra = 0

    bang_lich = []
    gia_tri_bieu_do = [so_du]

    khoang_thang = {
        "Hàng tháng": 1,
        "Hàng quý": 3,
        "6 tháng một lần": 6,
        "Hàng năm": 12
    }[tan_suat]

    ngay_hien_tai = ngay_bat_dau
    ky = 0

    while ngay_hien_tai < ngay_dao_han:
        ngay_tiep_theo = min(
            them_thang(ngay_hien_tai, khoang_thang),
            ngay_dao_han
        )

        so_ngay = (ngay_tiep_theo - ngay_hien_tai).days
        so_du_dau_ky = so_du

        if cach_tra_lai == "Tái tục cả gốc và lãi":
            tien_lai = so_du * lai_nam * so_ngay / 365
            so_du += tien_lai

        else:
            tien_lai = tien_goc * lai_nam * so_ngay / 365

            if cach_tra_lai == "Nhận lãi hàng tháng":
                lai_da_tra += tien_lai

        tong_lai += tien_lai
        ky += 1

        bang_lich.append({
            "Kỳ": ky,
            "Từ ngày": ngay_hien_tai.strftime("%d/%m/%Y"),
            "Đến ngày": ngay_tiep_theo.strftime("%d/%m/%Y"),
            "Số ngày": so_ngay,
            "Số dư đầu kỳ": round(so_du_dau_ky),
            "Tiền lãi": round(tien_lai),
            "Lãi đã trả": round(
                tien_lai if cach_tra_lai == "Nhận lãi hàng tháng" else 0
            ),
            "Số dư cuối kỳ": round(so_du)
        })

        if cach_tra_lai == "Tái tục cả gốc và lãi":
            gia_tri_bieu_do.append(so_du)
        else:
            gia_tri_bieu_do.append(tien_goc)

        ngay_hien_tai = ngay_tiep_theo

    if cach_tra_lai == "Tái tục cả gốc và lãi":
        tien_nhan_dao_han = so_du
        tong_nhan = so_du
        tong_lai = so_du - tien_goc

    elif cach_tra_lai == "Nhận lãi hàng tháng":
        tien_nhan_dao_han = tien_goc
        tong_nhan = tien_goc + lai_da_tra
        tong_lai = lai_da_tra

    else:
        tien_nhan_dao_han = tien_goc + tong_lai
        tong_nhan = tien_nhan_dao_han

        if bang_lich:
            bang_lich[-1]["Số dư cuối kỳ"] = round(tien_nhan_dao_han)

    return {
        "tien_goc": tien_goc,
        "lai_suat": lai_suat,
        "so_thang": so_thang,
        "ngay_bat_dau": ngay_bat_dau,
        "ngay_dao_han": ngay_dao_han,
        "cach_tra_lai": cach_tra_lai,
        "tong_lai": tong_lai,
        "lai_da_tra": lai_da_tra,
        "tien_dao_han": tien_nhan_dao_han,
        "tong_nhan": tong_nhan,
        "bang_lich": bang_lich,
        "bieu_do": gia_tri_bieu_do
    }


# ============================================================
# 5. TÍNH TOÁN TIỀN GỬI KHÔNG KỲ HẠN
# ============================================================

def tinh_khong_ky_han(
    tien_goc,
    lai_suat,
    ngay_bat_dau,
    so_thang,
    giao_dich,
    thay_doi_lai_suat
):
    """
    Tính lãi trên số dư thực tế từng ngày, cơ sở actual/365.
    Giao dịch có hiệu lực đầu ngày.
    Lãi được cộng vào số dư cuối tháng hoặc ngày cuối mô phỏng.
    """

    ngay_ket_thuc = them_thang(ngay_bat_dau, so_thang)

    giao_dich_theo_ngay = {}
    for gd in giao_dich:
        giao_dich_theo_ngay.setdefault(gd["ngay"], []).append(gd)

    lai_suat_theo_ngay = {}
    for thay_doi in thay_doi_lai_suat:
        lai_suat_theo_ngay[thay_doi["ngay"]] = (
            thay_doi["lai_suat"] / 100
        )

    so_du = float(tien_goc)
    lai_hien_tai = lai_suat / 100
    lai_tich_luy = 0
    tong_lai = 0

    lich_ngay = []
    lich_thang = []

    bieu_do = [so_du]

    tong_hop_thang = {}

    ngay = ngay_bat_dau

    while ngay < ngay_ket_thuc:

        if ngay in lai_suat_theo_ngay:
            lai_hien_tai = lai_suat_theo_ngay[ngay]

        so_du_dau_ngay = so_du
        tien_gui = 0
        tien_rut = 0

        for gd in giao_dich_theo_ngay.get(ngay, []):
            so_tien = gd["so_tien"]

            if gd["loai"] == "Gửi tiền":
                so_du += so_tien
                tien_gui += so_tien

            else:
                if so_tien > so_du:
                    raise ValueError(
                        "Số tiền rút vượt quá số dư vào ngày "
                        + ngay.strftime("%d/%m/%Y")
                    )

                so_du -= so_tien
                tien_rut += so_tien

        tien_lai_ngay = so_du * lai_hien_tai / 365
        lai_tich_luy += tien_lai_ngay
        tong_lai += tien_lai_ngay

        ngay_cuoi = (
            ngay == ngay_ket_thuc - timedelta(days=1)
        )

        da_cong_lai = 0

        if (
            ngay.day == monthrange(ngay.year, ngay.month)[1]
            or ngay_cuoi
        ):
            da_cong_lai = lai_tich_luy
            so_du += lai_tich_luy
            lai_tich_luy = 0

        khoa_thang = ngay.strftime("%Y-%m")

        if khoa_thang not in tong_hop_thang:
            tong_hop_thang[khoa_thang] = {
                "gui": 0,
                "rut": 0,
                "lai": 0,
                "da_cong": 0,
                "so_du": so_du
            }

        tong_hop_thang[khoa_thang]["gui"] += tien_gui
        tong_hop_thang[khoa_thang]["rut"] += tien_rut
        tong_hop_thang[khoa_thang]["lai"] += tien_lai_ngay
        tong_hop_thang[khoa_thang]["da_cong"] += da_cong_lai
        tong_hop_thang[khoa_thang]["so_du"] = so_du

        lich_ngay.append({
            "Ngày": ngay.strftime("%d/%m/%Y"),
            "Số dư đầu ngày": round(so_du_dau_ngay),
            "Tiền gửi": round(tien_gui),
            "Tiền rút": round(tien_rut),
            "Lãi trong ngày": round(tien_lai_ngay),
            "Lãi được cộng": round(da_cong_lai),
            "Số dư cuối ngày": round(so_du),
            "Lãi suất năm": f"{lai_hien_tai * 100:.2f}%"
        })

        if (
            ngay.day == monthrange(ngay.year, ngay.month)[1]
            or ngay_cuoi
        ):
            bieu_do.append(so_du)

        ngay += timedelta(days=1)

    for thang, du_lieu in tong_hop_thang.items():
        lich_thang.append({
            "Tháng": thang,
            "Tiền gửi": round(du_lieu["gui"]),
            "Tiền rút": round(du_lieu["rut"]),
            "Lãi phát sinh": round(du_lieu["lai"]),
            "Lãi đã cộng": round(du_lieu["da_cong"]),
            "Số dư cuối tháng": round(du_lieu["so_du"])
        })

    return {
        "tien_goc": tien_goc,
        "lai_suat": lai_suat,
        "ngay_bat_dau": ngay_bat_dau,
        "ngay_ket_thuc": ngay_ket_thuc,
        "so_thang": so_thang,
        "tong_lai": tong_lai,
        "so_du": so_du,
        "lich_ngay": lich_ngay,
        "lich_thang": lich_thang,
        "bieu_do": bieu_do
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
        tien_lai = so_du * lai_thang
        so_du += tien_lai + gui_hang_thang
        thang += 1

        lich.append({
            "Tháng": thang,
            "Tiền góp": round(gui_hang_thang),
            "Tiền lãi": round(tien_lai),
            "Tổng số dư": round(so_du)
        })

        bieu_do.append(so_du)

        if gui_hang_thang == 0 and lai_thang == 0:
            break

    return {
        "dat_muc_tieu": so_du >= muc_tieu,
        "so_thang": thang,
        "so_du": so_du,
        "lich": lich,
        "bieu_do": bieu_do
    }


# ============================================================
# 7. THANH ĐIỀU HƯỚNG
# ============================================================

with st.sidebar:

    st.markdown(
        '<div class="savora-brand">💎 SAVORA</div>',
        unsafe_allow_html=True
    )

    st.markdown(
        '<div class="savora-sub">NỀN TẢNG TIẾT KIỆM SỐ</div>',
        unsafe_allow_html=True
    )

    st.divider()

    trang = st.radio(
        "DANH MỤC",
        [
            "Tổng quan",
            "Tiết kiệm có kỳ hạn",
            "Tiết kiệm không kỳ hạn",
            "So sánh tiết kiệm",
            "Mục tiêu tiết kiệm",
            "Báo cáo tài chính"
        ]
    )

    st.divider()

    st.markdown("**TRẠNG THÁI HỆ THỐNG**")
    st.success("Hệ thống mô phỏng đang hoạt động")
    st.caption("Đơn vị tiền tệ: Việt Nam Đồng")
    st.caption("Phiên bản SAVORA 4.0")


# ============================================================
# 8. TRANG TỔNG QUAN
# ============================================================

if trang == "Tổng quan":

    st.markdown("""
    <div class="hero">
        <h2>Xin chào, chào mừng đến với SAVORA!</h2>
        <p>Quản lý tiền gửi, theo dõi lãi suất và xây dựng kế hoạch tài chính.</p>
        <small>Nền tảng quản lý tiết kiệm kỹ thuật số</small>
    </div>
    """, unsafe_allow_html=True)

    co_ky_han = st.session_state.ket_qua_co_ky_han
    khong_ky_han = st.session_state.ket_qua_khong_ky_han

    so_du_co_ky_han = (
        co_ky_han["tong_nhan"] if co_ky_han else 0
    )

    so_du_khong_ky_han = (
        khong_ky_han["so_du"] if khong_ky_han else 0
    )

    tong_so_du = so_du_co_ky_han + so_du_khong_ky_han

    tong_lai = (
        (co_ky_han["tong_lai"] if co_ky_han else 0)
        +
        (khong_ky_han["tong_lai"] if khong_ky_han else 0)
    )

    so_san_pham = (
        int(co_ky_han is not None)
        + int(khong_ky_han is not None)
    )

    st.subheader("Tổng quan tài chính")

    the_chi_so([
        ("TỔNG TIỀN TIẾT KIỆM", dinh_dang_tien(tong_so_du)),
        ("TỔNG TIỀN LÃI", dinh_dang_tien(tong_lai)),
        ("SẢN PHẨM ĐANG MÔ PHỎNG", str(so_san_pham))
    ])

    st.markdown("""
    <div class="account-card">
        <div class="account-label">TÀI KHOẢN TIẾT KIỆM SAVORA</div>
        <div style="font-size:17px;font-weight:700;">Tài khoản mô phỏng</div>
        <div class="account-label">TỔNG GIÁ TRỊ TÀI SẢN</div>
    </div>
    """, unsafe_allow_html=True)

    st.metric("Tổng tài sản tiết kiệm", dinh_dang_tien(tong_so_du))

    a, b = st.columns(2)

    with a:
        st.markdown("""
        <div class="bank-card">
            <div class="bank-card-title">🔒 Tiết kiệm có kỳ hạn</div>
            <p class="bank-card-description">
                Gửi tiền trong một khoảng thời gian xác định,
                hưởng mức lãi suất cố định theo mô phỏng.
            </p>
        </div>
        """, unsafe_allow_html=True)

        st.metric("Số dư có kỳ hạn", dinh_dang_tien(so_du_co_ky_han))

    with b:
        st.markdown("""
        <div class="bank-card">
            <div class="bank-card-title">💧 Tiết kiệm không kỳ hạn</div>
            <p class="bank-card-description">
                Linh hoạt gửi thêm và rút tiền,
                lãi được tính dựa trên số dư từng ngày.
            </p>
        </div>
        """, unsafe_allow_html=True)

        st.metric("Số dư không kỳ hạn", dinh_dang_tien(so_du_khong_ky_han))

    st.divider()

    st.subheader("Lịch sử giao dịch gần đây")

    if st.session_state.giao_dich:
        lich_su = sorted(
            st.session_state.giao_dich,
            key=lambda x: x["ngay"],
            reverse=True
        )

        bang = []

        for gd in lich_su[:8]:
            bang.append({
                "Ngày giao dịch": gd["ngay"].strftime("%d/%m/%Y"),
                "Loại giao dịch": gd["loai"],
                "Số tiền": dinh_dang_tien(gd["so_tien"])
            })

        bang_du_lieu(bang)

    else:
        st.info(
            "Bạn chưa có giao dịch nào. "
            "Hãy bắt đầu bằng cách tạo một khoản tiết kiệm."
        )

    st.caption(
        "Lưu ý: SAVORA là ứng dụng mô phỏng phục vụ học tập và trình diễn, "
        "không phải dịch vụ ngân hàng thực tế."
    )


# ============================================================
# 9. TIẾT KIỆM CÓ KỲ HẠN
# ============================================================

elif trang == "Tiết kiệm có kỳ hạn":

    st.title("Tiết kiệm có kỳ hạn")
    st.caption("Mô phỏng khoản tiền gửi với thời hạn và lãi suất xác định.")

    st.info(
        "Lãi suất mẫu dưới đây chỉ phục vụ mô phỏng. "
        "Đây không phải lãi suất cập nhật trực tiếp từ ngân hàng."
    )

    trai, phai = st.columns([1, 1.1])

    with trai:

        st.subheader("Thông tin khoản tiền gửi")

        tien_goc = nhap_tien(
            "Số tiền muốn gửi (VND)",
            100_000_000,
            "co_ky_han_tien_goc"
        )

        ngay_gui = st.date_input(
            "Ngày gửi tiền",
            value=date.today(),
            key="co_ky_han_ngay_gui"
        )

        ky_han = st.selectbox(
            "Kỳ hạn gửi",
            list(LAI_SUAT_MAU.keys()),
            format_func=lambda x: f"{x} tháng",
            key="co_ky_han_ky_han"
        )

        lai_suat = st.number_input(
            "Lãi suất năm (%)",
            min_value=0.0,
            max_value=100.0,
            value=float(LAI_SUAT_MAU[ky_han]),
            step=0.1,
            key="co_ky_han_lai_suat"
        )

        cach_tra_lai = st.selectbox(
            "Hình thức nhận lãi",
            [
                "Nhận lãi cuối kỳ",
                "Nhận lãi hàng tháng",
                "Tái tục cả gốc và lãi"
            ]
        )

        tan_suat = st.selectbox(
            "Tần suất tái đầu tư",
            [
                "Hàng tháng",
                "Hàng quý",
                "6 tháng một lần",
                "Hàng năm"
            ],
            disabled=cach_tra_lai != "Tái tục cả gốc và lãi"
        )

        tinh_toan = st.button(
            "Tính toán khoản tiết kiệm",
            type="primary",
            use_container_width=True
        )

    with phai:

        st.subheader("Bảng lãi suất tham khảo")

        bang_lai_suat = []

        for ky, lai in LAI_SUAT_MAU.items():
            bang_lai_suat.append({
                "Kỳ hạn": f"{ky} tháng",
                "Lãi suất năm": f"{lai:.2f}%"
            })

        bang_du_lieu(bang_lai_suat)

        st.markdown("""
        <div class="bank-card">
            <div class="bank-card-title">Đặc điểm sản phẩm</div>
            <p class="bank-card-description">
                • Lãi suất cố định trong thời hạn mô phỏng<br>
                • Có ngày đáo hạn cụ thể<br>
                • Nhiều hình thức nhận lãi<br>
                • Có thể mô phỏng tái đầu tư<br>
                • Có công cụ ước tính rút trước hạn
            </p>
        </div>
        """, unsafe_allow_html=True)

    if tinh_toan:

        if tien_goc <= 0:
            st.error("Số tiền gửi phải lớn hơn 0.")

        else:
            st.session_state.ket_qua_co_ky_han = tinh_co_ky_han(
                tien_goc,
                lai_suat,
                ngay_gui,
                ky_han,
                cach_tra_lai,
                tan_suat
            )

    ket_qua = st.session_state.ket_qua_co_ky_han

    if ket_qua:

        st.divider()
        st.subheader("Kết quả khoản tiết kiệm")

        the_chi_so([
            ("TIỀN GỐC", dinh_dang_tien(ket_qua["tien_goc"])),
            ("TỔNG TIỀN LÃI", dinh_dang_tien(ket_qua["tong_lai"])),
            ("TIỀN NHẬN ĐÁO HẠN", dinh_dang_tien(ket_qua["tien_dao_han"])),
            ("TỔNG GIÁ TRỊ NHẬN", dinh_dang_tien(ket_qua["tong_nhan"]))
        ])

        st.success(
            "Ngày đáo hạn: "
            + ket_qua["ngay_dao_han"].strftime("%d/%m/%Y")
        )

        if ket_qua["cach_tra_lai"] == "Nhận lãi hàng tháng":
            st.info(
                "Tổng lãi dự kiến nhận định kỳ: "
                + dinh_dang_tien(ket_qua["lai_da_tra"])
                + ". Tiền gốc được hoàn trả vào ngày đáo hạn."
            )

        st.subheader("Biểu đồ tăng trưởng tài sản")

        st.line_chart({
            "Giá trị khoản tiết kiệm": ket_qua["bieu_do"]
        })

        st.subheader("Lịch tính lãi chi tiết")

        bang_du_lieu(ket_qua["bang_lich"])

        st.divider()

        st.subheader("Mô phỏng rút tiền trước hạn")

        a, b = st.columns(2)

        with a:
            ngay_rut = st.date_input(
                "Ngày muốn rút tiền",
                value=min(
                    ket_qua["ngay_bat_dau"] + timedelta(days=30),
                    ket_qua["ngay_dao_han"]
                ),
                min_value=ket_qua["ngay_bat_dau"],
                max_value=ket_qua["ngay_dao_han"],
                key="ngay_rut_truoc_han"
            )

        with b:
            lai_suat_rut = st.number_input(
                "Lãi suất rút trước hạn (%/năm)",
                min_value=0.0,
                max_value=100.0,
                value=0.1,
                step=0.05
            )

        so_ngay_gui = (
            ngay_rut - ket_qua["ngay_bat_dau"]
        ).days

        tien_lai_rut = (
            ket_qua["tien_goc"]
            * lai_suat_rut / 100
            * so_ngay_gui / 365
        )

        tien_nhan_rut = ket_qua["tien_goc"] + tien_lai_rut

        the_chi_so([
            ("SỐ NGÀY ĐÃ GỬI", str(so_ngay_gui)),
            ("TIỀN LÃI ƯỚC TÍNH", dinh_dang_tien(tien_lai_rut)),
            ("TỔNG TIỀN ƯỚC TÍNH", dinh_dang_tien(tien_nhan_rut))
        ])

        st.warning(
            "Đây là kết quả mô phỏng. "
            "Quy định rút trước hạn thực tế tùy thuộc hợp đồng của ngân hàng."
        )


# ============================================================
# 10. TIẾT KIỆM KHÔNG KỲ HẠN
# ============================================================

elif trang == "Tiết kiệm không kỳ hạn":

    st.title("Tiết kiệm không kỳ hạn")
    st.caption("Quản lý số dư linh hoạt và mô phỏng lãi phát sinh từng ngày.")

    st.info(
        "Mô hình tính lãi theo số dư thực tế mỗi ngày, "
        "cơ sở 365 ngày/năm. Lãi được cộng vào cuối tháng."
    )

    a, b = st.columns(2)

    with a:

        tien_goc = nhap_tien(
            "Số tiền ban đầu (VND)",
            50_000_000,
            "khong_ky_han_tien_goc"
        )

        ngay_gui = st.date_input(
            "Ngày bắt đầu",
            value=date.today(),
            key="khong_ky_han_ngay_gui"
        )

        lai_suat = st.number_input(
            "Lãi suất năm (%)",
            min_value=0.0,
            max_value=100.0,
            value=0.5,
            step=0.05
        )

    with b:

        so_thang = st.number_input(
            "Thời gian mô phỏng (tháng)",
            min_value=1,
            max_value=120,
            value=12
        )

        st.markdown("""
        <div class="bank-card">
            <div class="bank-card-title">Đặc điểm tài khoản</div>
            <p class="bank-card-description">
                • Linh hoạt gửi và rút tiền<br>
                • Tính lãi dựa trên số dư thực tế<br>
                • Có thể thay đổi lãi suất<br>
                • Lãi được cộng theo tháng trong mô phỏng<br>
                • Theo dõi lịch sử giao dịch
            </p>
        </div>
        """, unsafe_allow_html=True)

    ngay_ket_thuc = them_thang(ngay_gui, int(so_thang))

    st.divider()
    st.subheader("Quản lý giao dịch")

    with st.form("form_giao_dich", clear_on_submit=True):

        c1, c2, c3 = st.columns(3)

        with c1:
            ngay_giao_dich = st.date_input(
                "Ngày giao dịch",
                value=ngay_gui
            )

        with c2:
            loai_giao_dich = st.selectbox(
                "Loại giao dịch",
                ["Gửi tiền", "Rút tiền"]
            )

        with c3:
            tien_giao_dich = st.text_input(
                "Số tiền giao dịch (VND)",
                value="1000000"
            )

        so_giao_dich = int(
            "".join(
                x for x in tien_giao_dich if x.isdigit()
            ) or "0"
        )

        st.caption(
            "Số tiền giao dịch: "
            + dinh_dang_tien(so_giao_dich)
            + " | "
            + tien_bang_chu(so_giao_dich)
        )

        them_giao_dich = st.form_submit_button("Thêm giao dịch")

        if them_giao_dich:

            if not ngay_gui <= ngay_giao_dich < ngay_ket_thuc:
                st.error("Ngày giao dịch nằm ngoài thời gian mô phỏng.")

            elif so_giao_dich <= 0:
                st.error("Số tiền giao dịch phải lớn hơn 0.")

            else:
                st.session_state.giao_dich.append({
                    "ngay": ngay_giao_dich,
                    "loai": loai_giao_dich,
                    "so_tien": so_giao_dich
                })

                st.session_state.ket_qua_khong_ky_han = None
                st.success("Đã thêm giao dịch.")

    if st.session_state.giao_dich:

        st.write("**Danh sách giao dịch đã nhập**")

        danh_sach_gd = []

        for gd in sorted(
            st.session_state.giao_dich,
            key=lambda x: x["ngay"]
        ):
            danh_sach_gd.append({
                "Ngày": gd["ngay"].strftime("%d/%m/%Y"),
                "Loại giao dịch": gd["loai"],
                "Số tiền": dinh_dang_tien(gd["so_tien"])
            })

        bang_du_lieu(danh_sach_gd)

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
                value=min(
                    ngay_gui + timedelta(days=30),
                    ngay_ket_thuc - timedelta(days=1)
                )
            )

        with c2:
            lai_suat_moi = st.number_input(
                "Lãi suất mới (%/năm)",
                min_value=0.0,
                max_value=100.0,
                value=0.75,
                step=0.05
            )

        them_lai_suat = st.form_submit_button("Thêm thay đổi lãi suất")

        if them_lai_suat:

            if not ngay_gui <= ngay_ap_dung < ngay_ket_thuc:
                st.error("Ngày áp dụng nằm ngoài thời gian mô phỏng.")

            else:
                st.session_state.thay_doi_lai_suat.append({
                    "ngay": ngay_ap_dung,
                    "lai_suat": lai_suat_moi
                })

                st.session_state.ket_qua_khong_ky_han = None
                st.success("Đã thêm thay đổi lãi suất.")

    if st.session_state.thay_doi_lai_suat:

        bang_thay_doi = []

        for item in sorted(
            st.session_state.thay_doi_lai_suat,
            key=lambda x: x["ngay"]
        ):
            bang_thay_doi.append({
                "Ngày hiệu lực": item["ngay"].strftime("%d/%m/%Y"),
                "Lãi suất mới": f'{item["lai_suat"]:.2f}%'
            })

        bang_du_lieu(bang_thay_doi)

        if st.button("Xóa toàn bộ thay đổi lãi suất"):
            st.session_state.thay_doi_lai_suat = []
            st.session_state.ket_qua_khong_ky_han = None
            st.rerun()

    st.divider()

    if st.button(
        "Tính toán tiền gửi không kỳ hạn",
        type="primary",
        use_container_width=True
    ):

        try:
            st.session_state.ket_qua_khong_ky_han = tinh_khong_ky_han(
                tien_goc,
                lai_suat,
                ngay_gui,
                int(so_thang),
                st.session_state.giao_dich,
                st.session_state.thay_doi_lai_suat
            )

            st.success("Đã hoàn thành tính toán.")

        except ValueError as loi:
            st.session_state.ket_qua_khong_ky_han = None
            st.error(str(loi))

    ket_qua = st.session_state.ket_qua_khong_ky_han

    if ket_qua:

        st.subheader("Kết quả tiết kiệm")

        the_chi_so([
            ("TIỀN GỐC BAN ĐẦU", dinh_dang_tien(ket_qua["tien_goc"])),
            ("TỔNG TIỀN LÃI", dinh_dang_tien(ket_qua["tong_lai"])),
            ("SỐ DƯ CUỐI KỲ", dinh_dang_tien(ket_qua["so_du"]))
        ])

        st.subheader("Biểu đồ biến động số dư")

        st.line_chart({
            "Số dư tài khoản": ket_qua["bieu_do"]
        })

        st.subheader("Bảng tổng hợp lãi theo tháng")

        bang_du_lieu(ket_qua["lich_thang"])

        with st.expander("Xem chi tiết từng ngày"):
            bang_du_lieu(ket_qua["lich_ngay"])


# ============================================================
# 11. SO SÁNH TIẾT KIỆM
# ============================================================

elif trang == "So sánh tiết kiệm":

    st.title("So sánh tiết kiệm")
    st.caption("So sánh lợi nhuận giữa các phương án gửi tiền.")

    a, b = st.columns(2)

    with a:

        tien_goc = nhap_tien(
            "Số tiền đầu tư (VND)",
            100_000_000,
            "so_sanh_tien_goc"
        )

        so_thang = st.selectbox(
            "Thời gian gửi",
            [3, 6, 9, 12, 18, 24, 36],
            index=3,
            format_func=lambda x: f"{x} tháng"
        )

    with b:

        lai_co_ky_han = st.number_input(
            "Lãi suất có kỳ hạn (%/năm)",
            min_value=0.0,
            max_value=100.0,
            value=5.5
        )

        lai_khong_ky_han = st.number_input(
            "Lãi suất không kỳ hạn (%/năm)",
            min_value=0.0,
            max_value=100.0,
            value=0.5
        )

    if st.button("So sánh hai sản phẩm", type="primary"):

        ngay_hien_tai = date.today()

        ket_qua_co_ky_han = tinh_co_ky_han(
            tien_goc,
            lai_co_ky_han,
            ngay_hien_tai,
            so_thang,
            "Nhận lãi cuối kỳ",
            "Hàng tháng"
        )

        ket_qua_khong_ky_han = tinh_khong_ky_han(
            tien_goc,
            lai_khong_ky_han,
            ngay_hien_tai,
            so_thang,
            [],
            []
        )

        st.session_state.ket_qua_so_sanh = {
            "co_ky_han": ket_qua_co_ky_han,
            "khong_ky_han": ket_qua_khong_ky_han
        }

    so_sanh = st.session_state.ket_qua_so_sanh

    if so_sanh:

        co_ky_han = so_sanh["co_ky_han"]
        khong_ky_han = so_sanh["khong_ky_han"]

        bang_so_sanh = [
            {
                "Sản phẩm": "Tiết kiệm có kỳ hạn",
                "Tiền gốc": dinh_dang_tien(tien_goc),
                "Tiền lãi": dinh_dang_tien(co_ky_han["tong_lai"]),
                "Tổng giá trị": dinh_dang_tien(co_ky_han["tong_nhan"])
            },
            {
                "Sản phẩm": "Tiết kiệm không kỳ hạn",
                "Tiền gốc": dinh_dang_tien(tien_goc),
                "Tiền lãi": dinh_dang_tien(khong_ky_han["tong_lai"]),
                "Tổng giá trị": dinh_dang_tien(khong_ky_han["so_du"])
            }
        ]

        bang_du_lieu(bang_so_sanh)

        chenh_lech = (
            co_ky_han["tong_nhan"]
            - khong_ky_han["so_du"]
        )

        if chenh_lech > 0:
            st.success(
                "Trong kịch bản này, gửi có kỳ hạn có giá trị cao hơn "
                + dinh_dang_tien(chenh_lech)
                + "."
            )

        elif chenh_lech < 0:
            st.info(
                "Trong kịch bản này, gửi không kỳ hạn có giá trị cao hơn "
                + dinh_dang_tien(abs(chenh_lech))
                + "."
            )

        else:
            st.info("Hai phương án có giá trị tương đương.")

    st.divider()
    st.subheader("So sánh lãi đơn và lãi kép")

    a, b = st.columns(2)

    with a:
        tien_dau_tu = nhap_tien(
            "Số tiền gốc (VND)",
            100_000_000,
            "so_sanh_lai_don_goc"
        )

        lai_nam = st.number_input(
            "Lãi suất năm (%)",
            min_value=0.0,
            max_value=100.0,
            value=6.0
        )

    with b:

        so_nam = st.number_input(
            "Thời gian đầu tư (năm)",
            min_value=0.1,
            max_value=100.0,
            value=5.0
        )

        tan_suat = st.selectbox(
            "Tần suất nhập lãi",
            [12, 4, 2, 1],
            format_func=lambda x: {
                12: "Hàng tháng",
                4: "Hàng quý",
                2: "6 tháng một lần",
                1: "Hàng năm"
            }[x]
        )

    lai_don = tien_dau_tu * lai_nam / 100 * so_nam

    tong_lai_kep = tien_dau_tu * (
        (1 + lai_nam / 100 / tan_suat)
        ** (tan_suat * so_nam)
    ) - tien_dau_tu

    the_chi_so([
        ("TIỀN LÃI ĐƠN", dinh_dang_tien(lai_don)),
        ("TIỀN LÃI KÉP", dinh_dang_tien(tong_lai_kep)),
        ("CHÊNH LỆCH", dinh_dang_tien(tong_lai_kep - lai_don))
    ])


# ============================================================
# 12. MỤC TIÊU TIẾT KIỆM
# ============================================================

elif trang == "Mục tiêu tiết kiệm":

    st.title("Mục tiêu tiết kiệm")
    st.caption("Lập kế hoạch tích lũy và theo dõi tiến độ đạt mục tiêu.")

    a, b = st.columns(2)

    with a:

        muc_tieu = nhap_tien(
            "Số tiền mục tiêu (VND)",
            200_000_000,
            "muc_tieu_tien"
        )

        hien_tai = nhap_tien(
            "Số tiền đang có (VND)",
            50_000_000,
            "muc_tieu_hien_tai"
        )

    with b:

        gui_hang_thang = nhap_tien(
            "Số tiền dự định tiết kiệm mỗi tháng (VND)",
            5_000_000,
            "muc_tieu_gui_hang_thang"
        )

        lai_suat = st.number_input(
            "Lợi suất kỳ vọng (%/năm)",
            min_value=0.0,
            max_value=100.0,
            value=5.0,
            step=0.1
        )

    if st.button("Tính kế hoạch tiết kiệm", type="primary"):

        st.session_state.ket_qua_muc_tieu = tinh_muc_tieu(
            muc_tieu,
            hien_tai,
            gui_hang_thang,
            lai_suat
        )

    ket_qua = st.session_state.ket_qua_muc_tieu

    if ket_qua:

        st.divider()

        if hien_tai >= muc_tieu:
            st.success("Bạn đã đạt mục tiêu tiết kiệm!")

        elif ket_qua["dat_muc_tieu"]:
            st.success(
                f"Dự kiến đạt mục tiêu sau {ket_qua['so_thang']} tháng."
            )

        else:
            st.warning(
                "Chưa đạt mục tiêu trong giới hạn mô phỏng 100 năm. "
                "Bạn có thể tăng số tiền tiết kiệm hàng tháng."
            )

        the_chi_so([
            ("MỤC TIÊU", dinh_dang_tien(muc_tieu)),
            ("SỐ DƯ DỰ KIẾN", dinh_dang_tien(ket_qua["so_du"])),
            ("THỜI GIAN DỰ KIẾN", f'{ket_qua["so_thang"]} tháng')
        ])

        tien_do = min(hien_tai / muc_tieu, 1.0) if muc_tieu > 0 else 0

        st.write("Tiến độ hiện tại")
        st.progress(tien_do)

        st.line_chart({
            "Dự kiến tích lũy": ket_qua["bieu_do"]
        })

        st.subheader("Kế hoạch tiết kiệm từng tháng")
        bang_du_lieu(ket_qua["lich"])


# ============================================================
# 13. BÁO CÁO TÀI CHÍNH
# ============================================================

elif trang == "Báo cáo tài chính":

    st.title("Báo cáo tài chính")
    st.caption("Tổng hợp các khoản tiết kiệm và lịch sử giao dịch.")

    co_ky_han = st.session_state.ket_qua_co_ky_han
    khong_ky_han = st.session_state.ket_qua_khong_ky_han

    bao_cao = []

    if co_ky_han:

        bao_cao.append({
            "Sản phẩm": "Tiết kiệm có kỳ hạn",
            "Tiền gốc": round(co_ky_han["tien_goc"]),
            "Tiền lãi": round(co_ky_han["tong_lai"]),
            "Tổng giá trị": round(co_ky_han["tong_nhan"]),
            "Ngày bắt đầu": co_ky_han["ngay_bat_dau"].isoformat(),
            "Ngày kết thúc": co_ky_han["ngay_dao_han"].isoformat()
        })

    if khong_ky_han:

        bao_cao.append({
            "Sản phẩm": "Tiết kiệm không kỳ hạn",
            "Tiền gốc": round(khong_ky_han["tien_goc"]),
            "Tiền lãi": round(khong_ky_han["tong_lai"]),
            "Tổng giá trị": round(khong_ky_han["so_du"]),
            "Ngày bắt đầu": khong_ky_han["ngay_bat_dau"].isoformat(),
            "Ngày kết thúc": (
                khong_ky_han["ngay_ket_thuc"] - timedelta(days=1)
            ).isoformat()
        })

    if bao_cao:

        bang_du_lieu(bao_cao)

        tai_csv(
            "Tải báo cáo tiết kiệm CSV",
            bao_cao,
            "savora_bao_cao_tiet_kiem.csv"
        )

    else:
        st.info("Chưa có kết quả mô phỏng để tạo báo cáo.")

    st.divider()
    st.subheader("Lịch sử giao dịch")

    if st.session_state.giao_dich:

        danh_sach = []

        for gd in sorted(
            st.session_state.giao_dich,
            key=lambda x: x["ngay"],
            reverse=True
        ):
            danh_sach.append({
                "Ngày": gd["ngay"].strftime("%d/%m/%Y"),
                "Loại giao dịch": gd["loai"],
                "Số tiền": round(gd["so_tien"])
            })

        bang_du_lieu(danh_sach)

        tai_csv(
            "Tải lịch sử giao dịch",
            danh_sach,
            "savora_lich_su_giao_dich.csv"
        )

    else:
        st.caption("Chưa có giao dịch nào.")

    st.divider()
    st.subheader("Lịch sử thay đổi lãi suất")

    if st.session_state.thay_doi_lai_suat:

        danh_sach_lai = []

        for item in sorted(
            st.session_state.thay_doi_lai_suat,
            key=lambda x: x["ngay"]
        ):
            danh_sach_lai.append({
                "Ngày hiệu lực": item["ngay"].strftime("%d/%m/%Y"),
                "Lãi suất mới": item["lai_suat"]
            })

        bang_du_lieu(danh_sach_lai)

        tai_csv(
            "Tải lịch sử lãi suất",
            danh_sach_lai,
            "savora_lich_su_lai_suat.csv"
        )

    else:
        st.caption("Chưa có thay đổi lãi suất.")


# ============================================================
# 14. CHÂN TRANG
# ============================================================

st.divider()

st.markdown("""
<div style="text-align:center;padding:16px;">
    <div style="font-size:20px;font-weight:850;color:#102A43;">
        💎 SAVORA
    </div>
    <div style="font-size:12px;color:#64748B;margin-top:5px;">
        Nền tảng quản lý tiết kiệm kỹ thuật số
    </div>
    <div style="font-size:11px;color:#94A3B8;margin-top:8px;">
        Phiên bản 4.0 | Mô phỏng tài chính phục vụ học tập
    </div>
    <div style="font-size:11px;color:#94A3B8;margin-top:4px;">
        SAVORA không phải ngân hàng và không thực hiện giao dịch tiền thật.
    </div>
</div>
""", unsafe_allow_html=True)
