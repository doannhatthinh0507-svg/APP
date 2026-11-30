import streamlit as st
import csv
import io
from datetime import date, timedelta
from calendar import monthrange

# ============================================================
# SAVORA 4.3 | ỨNG DỤNG QUẢN LÝ TIỀN GỬI TIẾT KIỆM
# Chỉ sử dụng Streamlit và thư viện có sẵn của Python
# ============================================================

st.set_page_config(
    page_title="SAVORA | Ngân hàng số",
    page_icon="💎",
    layout="wide",
    initial_sidebar_state="expanded"
)

# ============================================================
# 1. GIAO DIỆN HIỆN ĐẠI (Be Vietnam Pro, Sidebar Navigation)
#    Nền: #F4F7FA | Card: #FFFFFF | Chữ: #0F172A | Phụ: #64748B
#    Nhấn chính: #15803D (Xanh lá) | Nền chọn: #DCFCE7
# ============================================================

st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Be+Vietnam+Pro:wght@400;500;600;700;800&display=swap');

html, body, [class*="css"], .stApp, button, input, select, textarea {
    font-family: 'Be Vietnam Pro', -apple-system, BlinkMacSystemFont, sans-serif !important;
}

/* Nền tổng thể & khoảng trắng */
.stApp {
    background-color: #F4F7FA;
    color: #0F172A;
}
header[data-testid="stHeader"] {
    background-color: transparent;
}
.block-container {
    max-width: 1320px;
    padding: 2.2rem 2.5rem 3.5rem 2.5rem;
}

/* Sidebar cố định 260px */
section[data-testid="stSidebar"] {
    background-color: #FFFFFF;
    border-right: 1px solid #E2E8F0;
    width: 265px !important;
    min-width: 265px !important;
    max-width: 265px !important;
}
section[data-testid="stSidebar"] > div {
    padding-top: 1.2rem;
    padding-left: 1rem;
    padding-right: 1rem;
}

/* Logo thương hiệu SAVORA */
.sidebar-brand {
    display: flex;
    align-items: center;
    gap: 10px;
    margin-bottom: 4px;
}
.sidebar-brand-title {
    font-size: 21px;
    font-weight: 800;
    color: #0F172A;
    letter-spacing: -0.4px;
}
.sidebar-brand-sub {
    font-size: 12px;
    color: #64748B;
    margin-bottom: 18px;
}

/* Tiêu đề nhóm Danh mục trong Sidebar */
.nav-section-header {
    display: flex;
    align-items: center;
    justify-content: space-between;
    font-size: 13px;
    font-weight: 700;
    color: #1E293B;
    padding: 6px 8px 6px 4px;
    margin-top: 4px;
}

/* Vùng nền xám cực nhạt gom nhóm các mục con trong Sidebar */
section[data-testid="stSidebar"] [data-testid="stVerticalBlockBorderWrapper"] {
    background-color: #F8FAFC !important;
    border: 1px solid #F1F5F9 !important;
    border-radius: 14px !important;
    padding: 6px !important;
    box-shadow: none !important;
}

/* Sidebar Navigation: Mục KHÔNG được chọn */
[class*="st-key-nav_item_"] button {
    background-color: transparent !important;
    border: none !important;
    box-shadow: none !important;
    border-radius: 10px !important;
    justify-content: flex-start !important;
    padding: 8px 12px !important;
    min-height: 40px !important;
    margin-bottom: 2px !important;
    transition: background-color 0.15s ease !important;
}
[class*="st-key-nav_item_"] button:hover {
    background-color: #EEF2F6 !important;
    transform: none !important;
}
[class*="st-key-nav_item_"] button p,
[class*="st-key-nav_item_"] button span {
    color: #1E293B !important;
    font-weight: 500 !important;
    font-size: 13.5px !important;
}

/* Sidebar Navigation: Mục ĐANG ĐƯỢC CHỌN (Nền xanh nhạt, chữ & icon xanh đậm) */
[class*="st-key-nav_active_"] button {
    background-color: #DCFCE7 !important;
    border: none !important;
    box-shadow: none !important;
    border-radius: 10px !important;
    justify-content: flex-start !important;
    padding: 8px 12px !important;
    min-height: 40px !important;
    margin-bottom: 2px !important;
}
[class*="st-key-nav_active_"] button:hover {
    background-color: #DCFCE7 !important;
    transform: none !important;
}
[class*="st-key-nav_active_"] button p,
[class*="st-key-nav_active_"] button span {
    color: #15803D !important;
    font-weight: 700 !important;
    font-size: 13.5px !important;
}

/* Tiêu đề & chữ khu vực nội dung chính */
h1, h2, h3, h4 {
    color: #0F172A !important;
    font-weight: 700 !important;
    letter-spacing: -0.02em;
}
.section-title {
    font-size: 18px;
    font-weight: 700;
    color: #0F172A;
    margin: 26px 0 14px 0;
}
.chart-title {
    font-size: 15px;
    font-weight: 700;
    color: #0F172A;
    margin-bottom: 8px;
}
.greeting-sub {
    font-size: 13px;
    color: #64748B;
    margin-bottom: 2px;
}
.greeting-title {
    font-size: 24px;
    font-weight: 800;
    color: #0F172A;
    margin-bottom: 16px;
}

/* Card, Form & Container có viền ở nội dung chính */
section.main [data-testid="stMetric"],
section.main [data-testid="stForm"],
section.main [data-testid="stExpander"],
section.main [data-testid="stVerticalBlockBorderWrapper"] {
    background: #FFFFFF;
    border: 1px solid #E2E8F0 !important;
    border-radius: 14px !important;
    box-shadow: 0 2px 8px rgba(15, 23, 42, 0.03);
}
[data-testid="stMetric"], [data-testid="stForm"] {
    padding: 18px 20px;
}
[data-testid="stMetricLabel"] p {
    color: #64748B;
    font-size: 13px;
    font-weight: 500;
}
[data-testid="stMetricValue"] {
    color: #0F172A;
    font-weight: 700;
    font-size: 1.5rem;
}

/* Input */
.stTextInput input, .stNumberInput input, .stDateInput input {
    background: #FFFFFF;
    color: #0F172A;
    -webkit-text-fill-color: #0F172A;
    border-radius: 10px;
}

/* Nút bấm chuẩn ở nội dung chính */
section.main .stButton button,
.stDownloadButton button,
.stFormSubmitButton button {
    background: #FFFFFF;
    border: 1px solid #CBD5E1;
    border-radius: 12px;
    transition: all 0.18s ease;
    box-shadow: 0 1px 3px rgba(15, 23, 42, 0.03);
}
section.main .stButton button:hover, .stDownloadButton button:hover {
    border-color: #15803D;
    background: #F8FAFC;
    transform: translateY(-1px);
}
section.main .stButton button p,
.stDownloadButton button p,
.stFormSubmitButton button p {
    color: #0F172A !important;
    font-weight: 600;
    font-size: 14px;
}
section.main .stButton button[kind="primary"],
.stFormSubmitButton button[kind="primary"] {
    background: #15803D;
    border-color: #15803D;
}
section.main .stButton button[kind="primary"]:hover {
    background: #166534;
    border-color: #166534;
}
section.main .stButton button[kind="primary"] p {
    color: #FFFFFF !important;
}

/* Thẻ số dư Hero */
.hero-balance {
    position: relative;
    overflow: hidden;
    background: linear-gradient(115deg, #1E7E34 0%, #15803D 55%, #14532D 100%);
    border-radius: 16px;
    padding: 26px 30px;
    color: #FFFFFF;
    box-shadow: 0 8px 24px rgba(21, 128, 61, 0.18);
    margin-bottom: 8px;
}
.hero-balance-content {
    position: relative;
    z-index: 2;
}
.hero-title {
    font-size: 18px;
    font-weight: 700;
    color: #FFFFFF;
    margin-bottom: 4px;
}
.hero-status {
    font-size: 13px;
    color: rgba(255, 255, 255, 0.85);
    margin-bottom: 14px;
}
.hero-amount {
    font-size: 32px;
    font-weight: 800;
    letter-spacing: 0.5px;
    color: #FFFFFF;
}
.hero-svg-bg {
    position: absolute;
    right: 0;
    bottom: 0;
    height: 100%;
    width: 48%;
    opacity: 0.25;
    z-index: 1;
    pointer-events: none;
}

/* Nút lối tắt Chức năng ưa thích */
[class*="st-key-tat_"] button {
    min-height: 68px;
    border-radius: 14px !important;
    border: 1px solid #E2E8F0 !important;
    background: #FFFFFF !important;
    box-shadow: 0 2px 8px rgba(15, 23, 42, 0.03) !important;
    justify-content: flex-start !important;
    padding: 0 20px !important;
}
[class*="st-key-tat_"] button:hover {
    border-color: #15803D !important;
    box-shadow: 0 6px 16px rgba(21, 128, 61, 0.08) !important;
}

/* Thẻ Tổng quan tài chính */
.stat-card {
    background: #FFFFFF;
    border: 1px solid #E2E8F0;
    border-radius: 14px;
    padding: 18px 20px;
    display: flex;
    align-items: center;
    justify-content: space-between;
    box-shadow: 0 2px 8px rgba(15, 23, 42, 0.03);
    min-height: 92px;
}
.stat-left {
    display: flex;
    align-items: center;
    gap: 14px;
}
.stat-icon {
    width: 44px;
    height: 44px;
    border-radius: 12px;
    background: #ECFDF5;
    color: #15803D;
    display: flex;
    align-items: center;
    justify-content: center;
    font-size: 20px;
    flex-shrink: 0;
}
.stat-label {
    font-size: 13px;
    color: #64748B;
    font-weight: 500;
    margin-bottom: 3px;
}
.stat-value {
    font-size: 20px;
    font-weight: 800;
    color: #0F172A;
}

/* Empty state */
.empty-box {
    background: #FFFFFF;
    border: 1px solid #E2E8F0;
    border-radius: 16px;
    padding: 36px 20px 24px 20px;
    text-align: center;
    box-shadow: 0 2px 8px rgba(15, 23, 42, 0.03);
}
.empty-icon {
    width: 48px;
    height: 48px;
    border-radius: 50%;
    background: #ECFDF5;
    color: #15803D;
    display: inline-flex;
    align-items: center;
    justify-content: center;
    font-size: 22px;
    margin-bottom: 12px;
}
.empty-text {
    font-size: 14px;
    color: #475569;
    font-weight: 500;
}

/* Hộp hiển thị tiền bằng chữ */
.money-box {
    background: #ECFDF5;
    border: 1px solid #BBF7D0;
    border-radius: 12px;
    padding: 10px 14px;
    margin: -4px 0 14px 0;
}
.money-value {
    font-size: 16px;
    font-weight: 700;
    color: #15803D;
}
.money-note {
    font-size: 12px;
    color: #334155;
    margin-top: 2px;
}

/* Responsive cho màn hình laptop nhỏ */
@media (max-width: 1100px) {
    .block-container {
        padding: 1.5rem 1.2rem 2.5rem 1.2rem;
    }
    .hero-amount {
        font-size: 26px;
    }
    .stat-value {
        font-size: 17px;
    }
}
</style>
""", unsafe_allow_html=True)

MAU_BIEU_DO = "#15803D"
MAU_BIEU_DO_PHU = "#86EFAC"

# ============================================================
# 2. DỮ LIỆU MẶC ĐỊNH
# ============================================================

LAI_SUAT_MAU = {1: 2.0, 2: 2.5, 3: 3.5, 6: 4.5, 9: 4.8,
                12: 5.5, 18: 5.6, 24: 5.8, 36: 5.9}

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
    "trang": "Tổng quan",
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

MA_TIEN = "VND"
TY_GIA = 1.0


# ============================================================
# NGÔN NGỮ: mã nguồn dùng tiếng Việt, bảng EN dịch sang tiếng Anh
# ============================================================

EN = {
    'Tổng quan': 'Overview',
    'Tiết kiệm có kỳ hạn': 'Term deposit',
    'Tiết kiệm không kỳ hạn': 'Demand deposit',
    'So sánh tiết kiệm': 'Compare savings',
    'Mục tiêu tiết kiệm': 'Savings goal',
    'Quy đổi ngoại tệ': 'Currency converter',
    'Báo cáo tài chính': 'Financial report',
    'Danh mục': 'Categories',
    'Loại tiền tệ': 'Currency',
    'Nền tảng quản lý tài chính cá nhân': 'Personal finance platform',
    'Tỷ giá mẫu, không cập nhật tự động.': 'Sample rate, not updated automatically.',
    'Phiên bản SAVORA 4.3': 'SAVORA version 4.3',
    'Tổng quan tài chính': 'Financial overview',
    'Tổng tiền tiết kiệm': 'Total savings',
    'Tổng tiền lãi': 'Total interest',
    'Sản phẩm đang mô phỏng': 'Simulated products',
    'Số dư có kỳ hạn': 'Term deposit balance',
    'Số dư không kỳ hạn': 'Demand deposit balance',
    'Lịch sử giao dịch gần đây': 'Recent transactions',
    'Bạn chưa có giao dịch nào.': 'You have no transactions yet.',
    'Ngày giao dịch': 'Transaction date',
    'Loại giao dịch': 'Transaction type',
    'Số tiền': 'Amount',
    'Gửi tiền': 'Deposit',
    'Rút tiền': 'Withdraw',
    'Lãi suất mẫu chỉ phục vụ mô phỏng, không cập nhật từ ngân hàng.': 'Sample rates are for simulation only and are not updated from any bank.',
    'Thông tin khoản tiền gửi': 'Deposit details',
    'Số tiền muốn gửi': 'Deposit amount',
    'Ngày gửi tiền': 'Deposit date',
    'Kỳ hạn gửi': 'Term',
    'Lãi suất năm (%)': 'Annual interest rate (%)',
    'Hình thức nhận lãi': 'Interest payment',
    'Nhận lãi cuối kỳ': 'At maturity',
    'Nhận lãi hàng tháng': 'Monthly payout',
    'Tái tục cả gốc và lãi': 'Reinvest principal and interest',
    'Tần suất tái đầu tư': 'Reinvestment frequency',
    'Hàng tháng': 'Monthly',
    'Hàng quý': 'Quarterly',
    '6 tháng một lần': 'Every 6 months',
    'Hàng năm': 'Yearly',
    'Tính toán khoản tiết kiệm': 'Calculate deposit',
    'Bảng lãi suất tham khảo': 'Reference interest rates',
    'Kỳ hạn': 'Term',
    'Lãi suất năm': 'Annual rate',
    'Số tiền gửi phải lớn hơn 0.': 'The deposit must be greater than 0.',
    'Kết quả khoản tiết kiệm': 'Results',
    'Tiền gốc': 'Principal',
    'Nhận khi đáo hạn': 'Paid at maturity',
    'Tổng giá trị nhận': 'Total received',
    'Biểu đồ tăng trưởng tài sản': 'Growth chart',
    'Giá trị': 'Value',
    'Lịch tính lãi chi tiết': 'Interest schedule',
    'Kỳ': 'Period',
    'Từ ngày': 'From',
    'Đến ngày': 'To',
    'Số ngày': 'Days',
    'Số dư đầu kỳ': 'Opening balance',
    'Tiền lãi': 'Interest',
    'Lãi đã trả': 'Interest paid',
    'Số dư cuối kỳ': 'Closing balance',
    'Mô phỏng rút tiền trước hạn': 'Early withdrawal simulation',
    'Ngày muốn rút tiền': 'Withdrawal date',
    'Lãi suất rút trước hạn (%/năm)': 'Early withdrawal rate (%/year)',
    'Số ngày đã gửi': 'Days held',
    'Lãi ước tính': 'Estimated interest',
    'Tổng tiền ước tính': 'Estimated total',
    'Quy định thực tế tùy thuộc hợp đồng của ngân hàng.': 'Actual terms depend on the bank contract.',
    'Lãi tính theo số dư mỗi ngày (365 ngày/năm), cộng vào cuối tháng.': 'Interest accrues daily (365-day year) and is added at month end.',
    'Số tiền ban đầu': 'Initial amount',
    'Ngày bắt đầu': 'Start date',
    'Thời gian mô phỏng (tháng)': 'Simulation length (months)',
    'Quản lý giao dịch': 'Transactions',
    'Thêm giao dịch': 'Add transaction',
    'Ngày giao dịch nằm ngoài thời gian mô phỏng.': 'The transaction date is outside the simulation period.',
    'Số tiền giao dịch phải lớn hơn 0.': 'The amount must be greater than 0.',
    'Ngày': 'Date',
    'Xóa toàn bộ giao dịch': 'Delete all transactions',
    'Điều chỉnh lãi suất': 'Rate changes',
    'Ngày bắt đầu áp dụng': 'Effective from',
    'Lãi suất mới (%/năm)': 'New rate (%/year)',
    'Thêm thay đổi lãi suất': 'Add rate change',
    'Ngày áp dụng nằm ngoài thời gian mô phỏng.': 'The effective date is outside the simulation period.',
    'Đã thêm thay đổi lãi suất.': 'Rate change added.',
    'Ngày hiệu lực': 'Effective date',
    'Lãi suất mới': 'New rate',
    'Xóa toàn bộ thay đổi lãi suất': 'Delete all rate changes',
    'Tính toán tiền gửi không kỳ hạn': 'Calculate demand deposit',
    'Kết quả tiết kiệm': 'Results',
    'Tiền gốc ban đầu': 'Initial principal',
    'Biểu đồ biến động số dư': 'Balance chart',
    'Số dư': 'Balance',
    'Bảng tổng hợp lãi theo tháng': 'Monthly summary',
    'Xem chi tiết từng ngày': 'Show daily details',
    'Tháng': 'Month',
    'Tiền gửi': 'Deposits',
    'Tiền rút': 'Withdrawals',
    'Lãi phát sinh': 'Interest accrued',
    'Lãi đã cộng': 'Interest added',
    'Số dư cuối tháng': 'Month-end balance',
    'Số dư đầu ngày': 'Opening balance',
    'Lãi trong ngày': 'Daily interest',
    'Lãi được cộng': 'Interest added',
    'Số dư cuối ngày': 'Closing balance',
    'Số tiền đầu tư': 'Investment amount',
    'Thời gian gửi': 'Duration',
    'Lãi suất có kỳ hạn (%/năm)': 'Term rate (%/year)',
    'Lãi suất không kỳ hạn (%/năm)': 'Demand rate (%/year)',
    'So sánh hai sản phẩm': 'Compare the two products',
    'Sản phẩm': 'Product',
    'Tổng giá trị': 'Total value',
    'Hai phương án có giá trị tương đương.': 'Both options have the same value.',
    'So sánh lãi đơn và lãi kép': 'Simple vs compound interest',
    'Số tiền gốc': 'Principal amount',
    'Thời gian đầu tư (năm)': 'Investment period (years)',
    'Tần suất nhập lãi': 'Compounding frequency',
    'Tiền lãi đơn': 'Simple interest',
    'Tiền lãi kép': 'Compound interest',
    'Chênh lệch': 'Difference',
    'Số tiền mục tiêu': 'Target amount',
    'Số tiền đang có': 'Current amount',
    'Tiết kiệm mỗi tháng': 'Monthly saving',
    'Lợi suất kỳ vọng (%/năm)': 'Expected return (%/year)',
    'Tính kế hoạch tiết kiệm': 'Build savings plan',
    'Mục tiêu phải lớn hơn 0.': 'The target must be greater than 0.',
    'Bạn đã đạt mục tiêu tiết kiệm!': 'You have reached your goal!',
    'Chưa thể đạt mục tiêu với kế hoạch này.': 'This plan cannot reach the goal.',
    'Mục tiêu': 'Target',
    'Số dư dự kiến': 'Projected balance',
    'Thời gian dự kiến': 'Estimated time',
    'Tiến độ hiện tại': 'Current progress',
    'Dự kiến tích lũy': 'Projected savings',
    'Kế hoạch từng tháng': 'Monthly plan',
    'Tiền góp': 'Contribution',
    'Tổng số dư': 'Total balance',
    'Dùng tỷ giá mẫu hoặc tỷ giá bạn đã sửa ở thanh bên.': 'Uses sample rates or the rates you edited in the sidebar.',
    'Từ': 'From',
    'Sang': 'To',
    'Bảng tỷ giá đang dùng': 'Rates in use',
    'Mã': 'Code',
    'Tên': 'Name',
    'VND cho 1 đơn vị': 'VND per 1 unit',
    'Chưa có kết quả mô phỏng để tạo báo cáo.': 'No simulation results to report yet.',
    'Tải báo cáo CSV': 'Download report (CSV)',
    'Ngày kết thúc': 'End date',
    'Lịch sử giao dịch': 'Transaction history',
    'Tải lịch sử giao dịch': 'Download transactions',
    'Chưa có giao dịch nào.': 'No transactions yet.',
    'Lịch sử thay đổi lãi suất': 'Rate change history',
    'Tải lịch sử lãi suất': 'Download rate history',
    'Chưa có thay đổi lãi suất.': 'No rate changes yet.',
    'Chưa có dữ liệu.': 'No data yet.',
    'Ví dụ: 10000, 10.000 hoặc 1.234,50': 'Example: 10000, 10.000 or 1.234,50 (comma is the decimal mark)',
    'Vui lòng nhập số tiền lớn hơn 0 nếu cần.': 'Enter an amount greater than 0 if needed.',
    'Việt Nam Đồng': 'Vietnamese Dong',
    'Đô la Mỹ': 'US Dollar',
    'Bảng Anh': 'British Pound',
    'Yên Nhật': 'Japanese Yen',
    'Nhân dân tệ': 'Chinese Yuan',
    'Won Hàn Quốc': 'Korean Won',
    'Đô la Singapore': 'Singapore Dollar',
    'Đô la Úc': 'Australian Dollar',
    'Euro': 'Euro',
}


def L(vi, en):
    return en if st.session_state.get("ngon_ngu") == "en" else vi


def T(chuoi):
    if not isinstance(chuoi, str) or st.session_state.get("ngon_ngu") != "en":
        return chuoi
    if chuoi in EN:
        return EN[chuoi]
    goc, dau, duoi = chuoi.rpartition(" (")
    if dau and goc in EN:
        return EN[goc] + dau + duoi
    if chuoi.endswith(" tháng"):
        return chuoi.replace(" tháng", " months")
    return chuoi


def dich_bang(du_lieu):
    return [{T(k): T(v) for k, v in d.items()} for d in du_lieu]


# ============================================================
# 3. HÀM HỖ TRỢ
# ============================================================

def quy_doi(so_vnd):
    return round(so_vnd / TY_GIA, NGOAI_TE[MA_TIEN]["le"])


def viet_so(so, le):
    chuoi = f"{so:,.{le}f}"
    return chuoi.replace(",", "_").replace(".", ",").replace("_", ".")


def dinh_dang_tien(so_vnd):
    tien = NGOAI_TE[MA_TIEN]
    return viet_so(quy_doi(so_vnd), tien["le"]) + " " + tien["ky_hieu"]


def phan_tich_so(chuoi):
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
    so = quy_doi(so_vnd)
    if st.session_state.get("ngon_ngu") == "en":
        return ""
    nguyen = int(so)
    le = int(round((so - nguyen) * 100))
    chu = doc_so_nguyen(nguyen)
    if le:
        chu += " phẩy " + ("không " if le < 10 else "") + doc_so_nguyen(le)
    return (chu + " " + NGOAI_TE[MA_TIEN]["doc"]).capitalize() \
        if MA_TIEN == "VND" else \
        chu[0].upper() + chu[1:] + " " + NGOAI_TE[MA_TIEN]["doc"]


def lam_tron_dep(so):
    return float(f"{so:.2g}")


def gia_tri_goi_y(so_vnd):
    if MA_TIEN == "VND":
        return str(int(so_vnd))
    return str(int(lam_tron_dep(so_vnd / TY_GIA)))


def nhap_tien(nhan, mac_dinh_vnd, khoa):
    gia_tri = st.text_input(
        f"{T(nhan)} ({MA_TIEN})",
        value=gia_tri_goi_y(mac_dinh_vnd),
        key=f"{khoa}_{MA_TIEN}",
        help=T("Ví dụ: 10000, 10.000 hoặc 1.234,50")
    )
    so = round(phan_tich_so(gia_tri), NGOAI_TE[MA_TIEN]["le"])
    if so <= 0:
        st.caption(T("Vui lòng nhập số tiền lớn hơn 0 nếu cần."))
        return 0
    so_vnd = so * TY_GIA
    them = f" ≈ {viet_so(so_vnd, 0)} ₫" if MA_TIEN != "VND" else ""
    st.markdown(
        f'<div class="money-box">'
        f'<div class="money-value">{dinh_dang_tien(so_vnd)}</div>'
        f'<div class="money-note">{tien_bang_chu(so_vnd)}{them}</div>'
        f'</div>',
        unsafe_allow_html=True
    )
    return so_vnd


def them_thang(ngay, so_thang):
    vi_tri = ngay.month - 1 + int(so_thang)
    nam = ngay.year + vi_tri // 12
    thang = vi_tri % 12 + 1
    return date(nam, thang, min(ngay.day, monthrange(nam, thang)[1]))


def bang_du_lieu(du_lieu):
    if du_lieu:
        st.dataframe(dich_bang(du_lieu), use_container_width=True, hide_index=True)
    else:
        st.info(T("Chưa có dữ liệu."))


def doi_bang(du_lieu, cot_tien):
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
        {f"{T(ten)} ({MA_TIEN})": [quy_doi(v) for v in du_lieu_vnd]},
        color=MAU_BIEU_DO
    )


def tai_csv(ten_nut, du_lieu, ten_file):
    if not du_lieu:
        return
    du_lieu = dich_bang(du_lieu)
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
        o.metric(T(nhan), gia_tri)


def ve_the_tong_quan(bieu_tuong, nhan, gia_tri):
    return f"""
    <div class="stat-card">
        <div class="stat-left">
            <div class="stat-icon">{bieu_tuong}</div>
            <div>
                <div class="stat-label">{T(nhan)}</div>
                <div class="stat-value">{gia_tri}</div>
            </div>
        </div>
        <svg width="64" height="32" viewBox="0 0 64 32" fill="none">
            <path d="M2 26 C14 26, 18 14, 30 18 C42 22, 48 6, 62 8"
                  stroke="#15803D" stroke-width="2" stroke-linecap="round" opacity="0.55"/>
        </svg>
    </div>
    """


def chon_trang(ten_trang):
    st.session_state.trang = ten_trang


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
                        L("Số tiền rút vượt quá số dư vào ngày ", "Withdrawal exceeds the balance on ")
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
# 7. THANH ĐIỀU HƯỚNG (SIDEBAR NAVIGATION KHÔNG RADIO BUTTON)
# ============================================================

LOGO_SVG = """
<svg width="28" height="28" viewBox="0 0 32 32" fill="none" xmlns="http://www.w3.org/2000/svg">
  <rect x="16" y="1" width="21" height="21" rx="4.5" transform="rotate(45 16 1)" fill="#15803D"/>
  <path d="M16 7.5L18.1 13.9L24.5 16L18.1 18.1L16 24.5L13.9 18.1L7.5 16L13.9 13.9L16 7.5Z" fill="#FFFFFF"/>
</svg>
"""

DANH_SACH_MENU = [
    ("Tổng quan", ":material/bar_chart:"),
    ("Tiết kiệm có kỳ hạn", ":material/account_balance_wallet:"),
    ("Tiết kiệm không kỳ hạn", ":material/account_balance:"),
    ("So sánh tiết kiệm", ":material/swap_horiz:"),
    ("Mục tiêu tiết kiệm", ":material/track_changes:"),
    ("Quy đổi ngoại tệ", ":material/currency_exchange:"),
    ("Báo cáo tài chính", ":material/monitoring:"),
]

with st.sidebar:
    # Logo SVG + tên thương hiệu giống ảnh mẫu
    st.markdown(
        f'<div class="sidebar-brand">{LOGO_SVG}'
        f'<span class="sidebar-brand-title">SAVORA</span></div>'
        f'<div class="sidebar-brand-sub">{T("Nền tảng quản lý tài chính cá nhân")}</div>',
        unsafe_allow_html=True
    )

    # Nhãn Danh mục
    st.markdown(
        f'<div class="nav-section-header"><span>📁 &nbsp;{T("Danh mục")}</span><span>⌃</span></div>',
        unsafe_allow_html=True
    )

    # Vùng nền xám cực nhạt gom toàn bộ danh mục
    with st.container(border=True):
        for ten_muc, bieu_tuong in DANH_SACH_MENU:
            dang_chon = (st.session_state.trang == ten_muc)
            tien_to = "nav_active_" if dang_chon else "nav_item_"
            st.button(
                T(ten_muc),
                icon=bieu_tuong,
                key=f"{tien_to}{ten_muc}",
                on_click=chon_trang,
                args=(ten_muc,),
                use_container_width=True
            )

    st.divider()

    # Tùy chọn tiền tệ & ngôn ngữ
    MA_TIEN = st.selectbox(
        T("Loại tiền tệ"),
        list(NGOAI_TE),
        format_func=lambda m: f"{m} - {T(NGOAI_TE[m]['ten'])}",
        key="ma_tien"
    )

    if MA_TIEN != "VND":
        TY_GIA = st.number_input(
            L(f"Tỷ giá: 1 {MA_TIEN} = ? VND", f"Rate: 1 {MA_TIEN} = ? VND"),
            min_value=0.01,
            value=st.session_state.ty_gia[MA_TIEN],
            step=1.0,
            key=f"ty_gia_{MA_TIEN}"
        )
        st.session_state.ty_gia[MA_TIEN] = TY_GIA
        st.caption(T("Tỷ giá mẫu, không cập nhật tự động."))

    st.selectbox(
        "🌐 Ngôn ngữ / Language",
        ["vi", "en"],
        key="ngon_ngu",
        format_func=lambda x: {"vi": "Tiếng Việt", "en": "English"}[x]
    )
    st.caption(T("Phiên bản SAVORA 4.3"))

trang = st.session_state.trang

if MA_TIEN != "VND":
    st.warning(L(
        f"Đang hiển thị theo {MA_TIEN}. Lãi suất mẫu trong app là mô phỏng "
        "theo VND; thực tế tiền gửi USD tại Việt Nam có lãi suất 0%/năm.",
        f"Showing amounts in {MA_TIEN}. Sample rates simulate VND deposits; "
        "in Vietnam, real USD deposits earn 0% per year."))


# ============================================================
# 8. TỔNG QUAN (CÓ BIỂU ĐỒ PHÂN BỔ & TĂNG TRƯỞNG)
# ============================================================

if trang == "Tổng quan":

    ckh = st.session_state.ket_qua_co_ky_han
    kkh = st.session_state.ket_qua_khong_ky_han
    du_ckh = ckh["tong_nhan"] if ckh else 0
    du_kkh = kkh["so_du"] if kkh else 0
    tong_lai = (ckh["tong_lai"] if ckh else 0) + (kkh["tong_lai"] if kkh else 0)
    tong_goc = (ckh["tien_goc"] if ckh else 0) + (kkh["tien_goc"] if kkh else 0)

    col_head, col_toggle = st.columns([4, 1.2])
    with col_head:
        st.markdown(
            f'<div class="greeting-sub">👋 {L("Chào mừng trở lại,", "Welcome back,")}</div>'
            f'<div class="greeting-title">{L("Tài khoản mô phỏng SAVORA", "SAVORA demo account")}</div>',
            unsafe_allow_html=True
        )
    with col_toggle:
        st.write("")
        hien = st.toggle(L("Hiện số dư", "Show balance"), key="hien_so_du")

    so_du_hien = dinh_dang_tien(du_ckh + du_kkh) if hien else "•••••••••"

    st.markdown(
        f"""
        <div class="hero-balance">
            <div class="hero-balance-content">
                <div class="hero-title">{L("Tài khoản mô phỏng SAVORA", "SAVORA demo account")}</div>
                <div class="hero-status">{L("Trạng thái: Đang hoạt động", "Status: Active")}</div>
                <div class="hero-amount">{so_du_hien}</div>
            </div>
            <svg class="hero-svg-bg" viewBox="0 0 400 160" preserveAspectRatio="none">
                <rect x="190" y="90" width="22" height="70" rx="4" fill="#FFFFFF" opacity="0.25"/>
                <rect x="235" y="70" width="22" height="90" rx="4" fill="#FFFFFF" opacity="0.30"/>
                <rect x="280" y="50" width="22" height="110" rx="4" fill="#FFFFFF" opacity="0.35"/>
                <rect x="325" y="30" width="22" height="130" rx="4" fill="#FFFFFF" opacity="0.45"/>
                <path d="M0 140 Q 100 130, 170 95 T 310 55 T 400 35"
                      stroke="#86EFAC" stroke-width="3" fill="none"/>
            </svg>
        </div>
        """,
        unsafe_allow_html=True
    )

    st.markdown(f'<div class="section-title">{L("Chức năng ưa thích", "Favourite features")}</div>', unsafe_allow_html=True)

    loi_tat = [
        (":material/account_balance_wallet:", "Tiết kiệm có kỳ hạn"),
        (":material/account_balance:", "Tiết kiệm không kỳ hạn"),
        (":material/swap_horiz:", "So sánh tiết kiệm"),
        (":material/track_changes:", "Mục tiêu tiết kiệm"),
        (":material/currency_exchange:", "Quy đổi ngoại tệ"),
        (":material/monitoring:", "Báo cáo tài chính")
    ]
    for dau in (0, 3):
        cols = st.columns(3, gap="medium")
        for cot, (bieu_tuong, ten) in zip(cols, loi_tat[dau:dau + 3]):
            cot.button(
                T(ten),
                icon=bieu_tuong,
                key=f"tat_{ten}",
                on_click=chon_trang,
                args=(ten,),
                use_container_width=True
            )

    st.markdown(f'<div class="section-title">{T("Tổng quan tài chính")}</div>', unsafe_allow_html=True)
    c1, c2, c3 = st.columns(3, gap="medium")
    with c1:
        st.markdown(
            ve_the_tong_quan("💼", "Số dư có kỳ hạn", dinh_dang_tien(du_ckh) if hien else "•••••"),
            unsafe_allow_html=True
        )
    with c2:
        st.markdown(
            ve_the_tong_quan("🪙", "Số dư không kỳ hạn", dinh_dang_tien(du_kkh) if hien else "•••••"),
            unsafe_allow_html=True
        )
    with c3:
        st.markdown(
            ve_the_tong_quan("%", "Tổng tiền lãi", dinh_dang_tien(tong_lai) if hien else "•••••"),
            unsafe_allow_html=True
        )

    st.markdown(
        f'<div class="section-title">{L("Biểu đồ phân tích tài sản", "Asset analytics")}</div>',
        unsafe_allow_html=True
    )
    if ckh or kkh:
        col_chart1, col_chart2 = st.columns([1.15, 1], gap="medium")

        with col_chart1:
            with st.container(border=True):
                st.markdown(
                    f'<div class="chart-title">{L("Cơ cấu Tiền gốc & Tiền lãi", "Principal vs Interest")} ({MA_TIEN})</div>',
                    unsafe_allow_html=True
                )
                st.bar_chart(
                    {
                        L("Hạng mục", "Category"): [T("Tiền gốc"), T("Tổng tiền lãi")],
                        f"{T('Giá trị')} ({MA_TIEN})": [quy_doi(tong_goc), quy_doi(tong_lai)]
                    },
                    x=L("Hạng mục", "Category"),
                    y=f"{T('Giá trị')} ({MA_TIEN})",
                    color=MAU_BIEU_DO,
                    height=260
                )

        with col_chart2:
            with st.container(border=True):
                st.markdown(
                    f'<div class="chart-title">{L("Xu hướng tăng trưởng tài sản", "Asset growth trend")} ({MA_TIEN})</div>',
                    unsafe_allow_html=True
                )
                chuoi_ckh = ckh["bieu_do"] if ckh else []
                chuoi_kkh = kkh["bieu_do"] if kkh else []
                so_diem = max(len(chuoi_ckh), len(chuoi_kkh))
                tong_tang_truong = []
                for i in range(so_diem):
                    v1 = chuoi_ckh[min(i, len(chuoi_ckh) - 1)] if chuoi_ckh else 0
                    v2 = chuoi_kkh[min(i, len(chuoi_kkh) - 1)] if chuoi_kkh else 0
                    tong_tang_truong.append(quy_doi(v1 + v2))

                st.area_chart(
                    {f"{T('Tổng số dư')} ({MA_TIEN})": tong_tang_truong},
                    color=MAU_BIEU_DO,
                    height=260
                )
    else:
        with st.container(border=True):
            st.caption(L(
                "Hãy mô phỏng ít nhất một khoản Tiết kiệm có kỳ hạn hoặc Không kỳ hạn để xem biểu đồ phân tích tài sản tại đây.",
                "Simulate at least one Term or Demand deposit to view your asset analytics charts here."
            ))

    st.markdown(f'<div class="section-title">{T("Lịch sử giao dịch gần đây")}</div>', unsafe_allow_html=True)

    if st.session_state.giao_dich:
        moi_nhat = sorted(st.session_state.giao_dich,
                          key=lambda x: x["ngay"], reverse=True)[:8]
        bang_du_lieu([{
            "Ngày giao dịch": gd["ngay"].strftime("%d/%m/%Y"),
            "Loại giao dịch": gd["loai"],
            "Số tiền": dinh_dang_tien(gd["so_tien"])
        } for gd in moi_nhat])
    else:
        st.markdown(
            f"""
            <div class="empty-box">
                <div class="empty-icon">📄</div>
                <div class="empty-text">{T("Bạn chưa có giao dịch nào.")}</div>
            </div>
            """,
            unsafe_allow_html=True
        )
        _, col_btn, _ = st.columns([2, 1.4, 2])
        with col_btn:
            st.write("")
            st.button(
                L("+ Tạo giao dịch mới", "+ Create new transaction"),
                type="primary",
                use_container_width=True,
                on_click=chon_trang,
                args=("Tiết kiệm không kỳ hạn",)
            )


# ============================================================
# 9. TIẾT KIỆM CÓ KỲ HẠN
# ============================================================

elif trang == "Tiết kiệm có kỳ hạn":

    st.title(T("Tiết kiệm có kỳ hạn"))
    st.info(T("Lãi suất mẫu chỉ phục vụ mô phỏng, không cập nhật từ ngân hàng."))

    trai, phai = st.columns([1, 1.1], gap="large")

    with trai:
        st.subheader(T("Thông tin khoản tiền gửi"))
        tien_goc = nhap_tien("Số tiền muốn gửi", 100_000_000, "ckh_goc")
        ngay_gui = st.date_input(T("Ngày gửi tiền"), value=date.today(), key="ckh_ngay")
        ky_han = st.selectbox(T("Kỳ hạn gửi"), list(LAI_SUAT_MAU),
                              format_func=lambda x: T(f"{x} tháng"))
        lai_suat = st.number_input(
            T("Lãi suất năm (%)"), min_value=0.0, max_value=100.0,
            value=float(LAI_SUAT_MAU[ky_han]), step=0.1)
        cach_tra_lai = st.selectbox(T("Hình thức nhận lãi"), [
            "Nhận lãi cuối kỳ", "Nhận lãi hàng tháng",
            "Tái tục cả gốc và lãi"], format_func=T)
        tan_suat = st.selectbox(
            T("Tần suất tái đầu tư"),
            ["Hàng tháng", "Hàng quý", "6 tháng một lần", "Hàng năm"],
            format_func=T,
            disabled=cach_tra_lai != "Tái tục cả gốc và lãi")
        tinh_toan = st.button(T("Tính toán khoản tiết kiệm"), type="primary",
                              use_container_width=True)

    with phai:
        st.subheader(T("Bảng lãi suất tham khảo"))
        bang_du_lieu([{"Kỳ hạn": f"{k} tháng", "Lãi suất năm": f"{v:.2f}%"}
                      for k, v in LAI_SUAT_MAU.items()])

    if tinh_toan:
        if tien_goc <= 0:
            st.error(T("Số tiền gửi phải lớn hơn 0."))
        else:
            st.session_state.ket_qua_co_ky_han = tinh_co_ky_han(
                tien_goc, lai_suat, ngay_gui, ky_han, cach_tra_lai, tan_suat)

    kq = st.session_state.ket_qua_co_ky_han

    if kq:
        st.divider()
        st.subheader(T("Kết quả khoản tiết kiệm"))
        the_chi_so([
            ("Tiền gốc", dinh_dang_tien(kq["tien_goc"])),
            ("Tổng tiền lãi", dinh_dang_tien(kq["tong_lai"])),
            ("Nhận khi đáo hạn", dinh_dang_tien(kq["tien_dao_han"])),
            ("Tổng giá trị nhận", dinh_dang_tien(kq["tong_nhan"]))
        ])
        st.success(L("Ngày đáo hạn: ", "Maturity date: ") + kq["ngay_dao_han"].strftime("%d/%m/%Y"))

        if kq["cach_tra_lai"] == "Nhận lãi hàng tháng":
            st.info(L("Tổng lãi nhận định kỳ: ", "Total periodic interest: ") + dinh_dang_tien(kq["lai_da_tra"]))

        st.subheader(T("Biểu đồ tăng trưởng tài sản"))
        ve_bieu_do("Giá trị", kq["bieu_do"])

        st.subheader(T("Lịch tính lãi chi tiết"))
        bang_du_lieu(doi_bang(
            kq["bang_lich"],
            ["Số dư đầu kỳ", "Tiền lãi", "Lãi đã trả", "Số dư cuối kỳ"]))

        st.divider()
        st.subheader(T("Mô phỏng rút tiền trước hạn"))
        a, b = st.columns(2)
        with a:
            ngay_rut = st.date_input(
                T("Ngày muốn rút tiền"),
                value=min(kq["ngay_bat_dau"] + timedelta(days=30), kq["ngay_dao_han"]),
                min_value=kq["ngay_bat_dau"],
                max_value=kq["ngay_dao_han"])
        with b:
            lai_rut = st.number_input(
                T("Lãi suất rút trước hạn (%/năm)"),
                min_value=0.0, max_value=100.0, value=0.1, step=0.05)

        so_ngay = (ngay_rut - kq["ngay_bat_dau"]).days
        lai_nhan = kq["tien_goc"] * lai_rut / 100 * so_ngay / 365
        the_chi_so([
            ("Số ngày đã gửi", str(so_ngay)),
            ("Lãi ước tính", dinh_dang_tien(lai_nhan)),
            ("Tổng tiền ước tính", dinh_dang_tien(kq["tien_goc"] + lai_nhan))
        ])
        st.warning(T("Quy định thực tế tùy thuộc hợp đồng của ngân hàng."))


# ============================================================
# 10. TIẾT KIỆM KHÔNG KỲ HẠN
# ============================================================

elif trang == "Tiết kiệm không kỳ hạn":

    st.title(T("Tiết kiệm không kỳ hạn"))
    st.info(T("Lãi tính theo số dư mỗi ngày (365 ngày/năm), cộng vào cuối tháng."))

    a, b = st.columns(2, gap="large")
    with a:
        tien_goc = nhap_tien("Số tiền ban đầu", 50_000_000, "kkh_goc")
        ngay_gui = st.date_input(T("Ngày bắt đầu"), value=date.today(), key="kkh_ngay")
    with b:
        lai_suat = st.number_input(T("Lãi suất năm (%)"), min_value=0.0,
                                   max_value=100.0, value=0.5, step=0.05)
        so_thang = st.number_input(T("Thời gian mô phỏng (tháng)"),
                                   min_value=1, max_value=120, value=12)

    ngay_ket_thuc = them_thang(ngay_gui, int(so_thang))

    st.divider()
    st.subheader(T("Quản lý giao dịch"))

    with st.form("form_giao_dich", clear_on_submit=True):
        c1, c2, c3 = st.columns(3)
        with c1:
            ngay_gd = st.date_input(T("Ngày giao dịch"), value=ngay_gui)
        with c2:
            loai_gd = st.selectbox(T("Loại giao dịch"), ["Gửi tiền", "Rút tiền"], format_func=T)
        with c3:
            chuoi_tien = st.text_input(
                L(f"Số tiền giao dịch ({MA_TIEN})", f"Amount ({MA_TIEN})"),
                value=gia_tri_goi_y(1_000_000),
                key=f"gd_tien_{MA_TIEN}")

        if st.form_submit_button(T("Thêm giao dịch"), type="primary"):
            so_vnd = round(phan_tich_so(chuoi_tien), NGOAI_TE[MA_TIEN]["le"]) * TY_GIA
            if not ngay_gui <= ngay_gd < ngay_ket_thuc:
                st.error(T("Ngày giao dịch nằm ngoài thời gian mô phỏng."))
            elif so_vnd <= 0:
                st.error(T("Số tiền giao dịch phải lớn hơn 0."))
            else:
                st.session_state.giao_dich.append(
                    {"ngay": ngay_gd, "loai": loai_gd, "so_tien": so_vnd})
                st.session_state.ket_qua_khong_ky_han = None
                st.success(L("Đã thêm: ", "Added: ") + f"{T(loai_gd)} {dinh_dang_tien(so_vnd)}")

    if st.session_state.giao_dich:
        bang_du_lieu([{
            "Ngày": gd["ngay"].strftime("%d/%m/%Y"),
            "Loại giao dịch": gd["loai"],
            "Số tiền": dinh_dang_tien(gd["so_tien"])
        } for gd in sorted(st.session_state.giao_dich, key=lambda x: x["ngay"])])

        if st.button(T("Xóa toàn bộ giao dịch")):
            st.session_state.giao_dich = []
            st.session_state.ket_qua_khong_ky_han = None
            st.rerun()

    st.divider()
    st.subheader(T("Điều chỉnh lãi suất"))

    with st.form("form_doi_lai_suat", clear_on_submit=True):
        c1, c2 = st.columns(2)
        with c1:
            ngay_ap_dung = st.date_input(
                T("Ngày bắt đầu áp dụng"),
                value=min(ngay_gui + timedelta(days=30), ngay_ket_thuc - timedelta(days=1)))
        with c2:
            lai_moi = st.number_input(
                T("Lãi suất mới (%/năm)"), min_value=0.0, max_value=100.0,
                value=0.75, step=0.05)

        if st.form_submit_button(T("Thêm thay đổi lãi suất")):
            if not ngay_gui <= ngay_ap_dung < ngay_ket_thuc:
                st.error(T("Ngày áp dụng nằm ngoài thời gian mô phỏng."))
            else:
                st.session_state.thay_doi_lai_suat.append(
                    {"ngay": ngay_ap_dung, "lai_suat": lai_moi})
                st.session_state.ket_qua_khong_ky_han = None
                st.success(T("Đã thêm thay đổi lãi suất."))

    if st.session_state.thay_doi_lai_suat:
        bang_du_lieu([{
            "Ngày hiệu lực": x["ngay"].strftime("%d/%m/%Y"),
            "Lãi suất mới": f'{x["lai_suat"]:.2f}%'
        } for x in sorted(st.session_state.thay_doi_lai_suat, key=lambda x: x["ngay"])])

        if st.button(T("Xóa toàn bộ thay đổi lãi suất")):
            st.session_state.thay_doi_lai_suat = []
            st.session_state.ket_qua_khong_ky_han = None
            st.rerun()

    st.divider()

    if st.button(T("Tính toán tiền gửi không kỳ hạn"), type="primary", use_container_width=True):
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
        st.subheader(T("Kết quả tiết kiệm"))
        the_chi_so([
            ("Tiền gốc ban đầu", dinh_dang_tien(kq["tien_goc"])),
            ("Tổng tiền lãi", dinh_dang_tien(kq["tong_lai"])),
            ("Số dư cuối kỳ", dinh_dang_tien(kq["so_du"]))
        ])
        st.subheader(T("Biểu đồ biến động số dư"))
        ve_bieu_do("Số dư", kq["bieu_do"])

        st.subheader(T("Bảng tổng hợp lãi theo tháng"))
        bang_du_lieu(doi_bang(kq["lich_thang"], [
            "Tiền gửi", "Tiền rút", "Lãi phát sinh",
            "Lãi đã cộng", "Số dư cuối tháng"]))

        with st.expander(T("Xem chi tiết từng ngày")):
            bang_du_lieu(doi_bang(kq["lich_ngay"], [
                "Số dư đầu ngày", "Tiền gửi", "Tiền rút",
                "Lãi trong ngày", "Lãi được cộng", "Số dư cuối ngày"]))


# ============================================================
# 11. SO SÁNH TIẾT KIỆM
# ============================================================

elif trang == "So sánh tiết kiệm":

    st.title(T("So sánh tiết kiệm"))
    a, b = st.columns(2, gap="large")
    with a:
        tien_goc = nhap_tien("Số tiền đầu tư", 100_000_000, "ss_goc")
        so_thang = st.selectbox(T("Thời gian gửi"), [3, 6, 9, 12, 18, 24, 36],
                                index=3, format_func=lambda x: T(f"{x} tháng"))
    with b:
        lai_ckh = st.number_input(T("Lãi suất có kỳ hạn (%/năm)"),
                                  min_value=0.0, max_value=100.0, value=5.5)
        lai_kkh = st.number_input(T("Lãi suất không kỳ hạn (%/năm)"),
                                  min_value=0.0, max_value=100.0, value=0.5)

    if st.button(T("So sánh hai sản phẩm"), type="primary"):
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
            st.success(L("Gửi có kỳ hạn cao hơn ", "Term deposit earns more by ") + dinh_dang_tien(chenh) + ".")
        elif chenh < 0:
            st.info(L("Gửi không kỳ hạn cao hơn ", "Demand deposit earns more by ") + dinh_dang_tien(-chenh) + ".")
        else:
            st.info(T("Hai phương án có giá trị tương đương."))

        with st.container(border=True):
            st.markdown(
                f'<div class="chart-title">{L("Biểu đồ so sánh tổng giá trị nhận được", "Total value comparison")} ({MA_TIEN})</div>',
                unsafe_allow_html=True
            )
            st.bar_chart(
                {
                    T("Sản phẩm"): [T("Tiết kiệm có kỳ hạn"), T("Tiết kiệm không kỳ hạn")],
                    T("Tiền gốc"): [quy_doi(ss["goc"]), quy_doi(ss["goc"])],
                    T("Tiền lãi"): [quy_doi(ss["ckh"]["tong_lai"]), quy_doi(ss["kkh"]["tong_lai"])]
                },
                x=T("Sản phẩm"),
                y=[T("Tiền gốc"), T("Tiền lãi")],
                color=[MAU_BIEU_DO, MAU_BIEU_DO_PHU],
                height=280
            )

    st.divider()
    st.subheader(T("So sánh lãi đơn và lãi kép"))
    a, b = st.columns(2, gap="large")
    with a:
        goc = nhap_tien("Số tiền gốc", 100_000_000, "ss_lai_goc")
        lai_nam = st.number_input(T("Lãi suất năm (%)"), min_value=0.0,
                                  max_value=100.0, value=6.0)
    with b:
        so_nam = st.number_input(T("Thời gian đầu tư (năm)"), min_value=0.1,
                                 max_value=100.0, value=5.0)
        tan_suat = st.selectbox(
            T("Tần suất nhập lãi"), [12, 4, 2, 1],
            format_func=lambda x: T({12: "Hàng tháng", 4: "Hàng quý",
                                     2: "6 tháng một lần", 1: "Hàng năm"}[x]))

    lai_don = goc * lai_nam / 100 * so_nam
    lai_kep = goc * (1 + lai_nam / 100 / tan_suat) ** (tan_suat * so_nam) - goc
    the_chi_so([
        ("Tiền lãi đơn", dinh_dang_tien(lai_don)),
        ("Tiền lãi kép", dinh_dang_tien(lai_kep)),
        ("Chênh lệch", dinh_dang_tien(lai_kep - lai_don))
    ])

    if goc > 0:
        so_buoc = max(2, int(so_nam))
        ds_don = [quy_doi(goc + goc * lai_nam / 100 * (so_nam * i / so_buoc)) for i in range(so_buoc + 1)]
        ds_kep = [quy_doi(goc * (1 + lai_nam / 100 / tan_suat) ** (tan_suat * so_nam * i / so_buoc)) for i in range(so_buoc + 1)]

        with st.container(border=True):
            st.markdown(
                f'<div class="chart-title">{L("Tăng trưởng Lãi đơn vs Lãi kép theo thời gian", "Simple vs Compound growth over time")} ({MA_TIEN})</div>',
                unsafe_allow_html=True
            )
            st.line_chart(
                {
                    L("Lãi đơn", "Simple interest"): ds_don,
                    L("Lãi kép", "Compound interest"): ds_kep
                },
                color=[MAU_BIEU_DO_PHU, MAU_BIEU_DO],
                height=280
            )


# ============================================================
# 12. MỤC TIÊU TIẾT KIỆM
# ============================================================

elif trang == "Mục tiêu tiết kiệm":

    st.title(T("Mục tiêu tiết kiệm"))
    a, b = st.columns(2, gap="large")
    with a:
        muc_tieu = nhap_tien("Số tiền mục tiêu", 200_000_000, "mt_tien")
        hien_tai = nhap_tien("Số tiền đang có", 50_000_000, "mt_hien_tai")
    with b:
        hang_thang = nhap_tien("Tiết kiệm mỗi tháng", 5_000_000, "mt_thang")
        lai_suat = st.number_input(T("Lợi suất kỳ vọng (%/năm)"), min_value=0.0,
                                   max_value=100.0, value=5.0, step=0.1)

    if st.button(T("Tính kế hoạch tiết kiệm"), type="primary"):
        if muc_tieu <= 0:
            st.error(T("Mục tiêu phải lớn hơn 0."))
        else:
            st.session_state.ket_qua_muc_tieu = tinh_muc_tieu(
                muc_tieu, hien_tai, hang_thang, lai_suat)

    kq = st.session_state.ket_qua_muc_tieu

    if kq:
        st.divider()
        if kq["hien_tai"] >= kq["muc_tieu"]:
            st.success(T("Bạn đã đạt mục tiêu tiết kiệm!"))
        elif kq["dat_muc_tieu"]:
            st.success(L(f"Dự kiến đạt mục tiêu sau {kq['so_thang']} tháng.", f"Goal reached in about {kq['so_thang']} months."))
        else:
            st.warning(T("Chưa thể đạt mục tiêu với kế hoạch này."))

        the_chi_so([
            ("Mục tiêu", dinh_dang_tien(kq["muc_tieu"])),
            ("Số dư dự kiến", dinh_dang_tien(kq["so_du"])),
            ("Thời gian dự kiến", T(f"{kq['so_thang']} tháng"))
        ])
        st.write(T("Tiến độ hiện tại"))
        st.progress(min(kq["hien_tai"] / kq["muc_tieu"], 1.0))
        ve_bieu_do("Dự kiến tích lũy", kq["bieu_do"])

        st.subheader(T("Kế hoạch từng tháng"))
        bang_du_lieu(doi_bang(kq["lich"], ["Tiền góp", "Tiền lãi", "Tổng số dư"]))


# ============================================================
# 13. QUY ĐỔI NGOẠI TỆ
# ============================================================

elif trang == "Quy đổi ngoại tệ":

    st.title(T("Quy đổi ngoại tệ"))
    st.caption(T("Dùng tỷ giá mẫu hoặc tỷ giá bạn đã sửa ở thanh bên."))

    bang_ty_gia = st.session_state.ty_gia

    a, b, c = st.columns(3)
    with a:
        chuoi = st.text_input(T("Số tiền"), value="100")
    with b:
        tu = st.selectbox(T("Từ"), list(NGOAI_TE), index=1)
    with c:
        sang = st.selectbox(T("Sang"), list(NGOAI_TE), index=0)

    so = phan_tich_so(chuoi)
    ket_qua = so * bang_ty_gia[tu] / bang_ty_gia[sang]
    st.metric(
        f"{viet_so(so, NGOAI_TE[tu]['le'])} {tu} " + L("bằng", "equals"),
        f"{viet_so(ket_qua, NGOAI_TE[sang]['le'])} {sang}")

    st.subheader(T("Bảng tỷ giá đang dùng"))
    bang_du_lieu([{
        "Mã": m,
        "Tên": T(NGOAI_TE[m]["ten"]),
        "VND cho 1 đơn vị": viet_so(bang_ty_gia[m], 2)
    } for m in NGOAI_TE if m != "VND"])


# ============================================================
# 14. BÁO CÁO TÀI CHÍNH
# ============================================================

elif trang == "Báo cáo tài chính":

    st.title(T("Báo cáo tài chính"))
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
        with st.container(border=True):
            st.markdown(
                f'<div class="chart-title">{L("Tổng hợp Tiền gốc và Tiền lãi theo sản phẩm", "Principal & Interest by product")} ({MA_TIEN})</div>',
                unsafe_allow_html=True
            )
            st.bar_chart(
                {
                    T("Sản phẩm"): [T(d["Sản phẩm"]) for d in bao_cao],
                    T("Tiền gốc"): [quy_doi(d["Tiền gốc"]) for d in bao_cao],
                    T("Tiền lãi"): [quy_doi(d["Tiền lãi"]) for d in bao_cao],
                },
                x=T("Sản phẩm"),
                y=[T("Tiền gốc"), T("Tiền lãi")],
                color=[MAU_BIEU_DO, MAU_BIEU_DO_PHU],
                height=280
            )

        bang = doi_bang(bao_cao, ["Tiền gốc", "Tiền lãi", "Tổng giá trị"])
        bang_du_lieu(bang)
        tai_csv(T("Tải báo cáo CSV"), bang, f"savora_bao_cao_{MA_TIEN}.csv")
    else:
        st.info(T("Chưa có kết quả mô phỏng để tạo báo cáo."))

    st.divider()
    st.subheader(T("Lịch sử giao dịch"))

    if st.session_state.giao_dich:
        ds = doi_bang([{
            "Ngày": gd["ngay"].strftime("%d/%m/%Y"),
            "Loại giao dịch": gd["loai"],
            "Số tiền": gd["so_tien"]
        } for gd in sorted(st.session_state.giao_dich,
                           key=lambda x: x["ngay"], reverse=True)], ["Số tiền"])
        bang_du_lieu(ds)
        tai_csv(T("Tải lịch sử giao dịch"), ds, f"savora_giao_dich_{MA_TIEN}.csv")
    else:
        st.caption(T("Chưa có giao dịch nào."))

    st.divider()
    st.subheader(T("Lịch sử thay đổi lãi suất"))

    if st.session_state.thay_doi_lai_suat:
        ds_lai = [{
            "Ngày hiệu lực": x["ngay"].strftime("%d/%m/%Y"),
            "Lãi suất mới": x["lai_suat"]
        } for x in sorted(st.session_state.thay_doi_lai_suat, key=lambda x: x["ngay"])]
        bang_du_lieu(ds_lai)
        tai_csv(T("Tải lịch sử lãi suất"), ds_lai, "savora_lai_suat.csv")
    else:
        st.caption(T("Chưa có thay đổi lãi suất."))


# ============================================================
# 15. CHÂN TRANG
# ============================================================

st.divider()
st.caption(L(
    "💎 SAVORA 4.3 | Mô phỏng tài chính phục vụ học tập. "
    "SAVORA không phải ngân hàng và không thực hiện giao dịch tiền thật.",
    "💎 SAVORA 4.3 | A financial simulation for learning. "
    "SAVORA is not a bank and handles no real money."))
