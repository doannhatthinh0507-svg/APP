import streamlit as st
import csv
import io
import html
from urllib.parse import quote
from datetime import date, datetime, timedelta
from calendar import monthrange

# ============================================================
# SAVORA 5.0 | ỨNG DỤNG MÔ PHỎNG QUẢN LÝ TIẾT KIỆM CÁ NHÂN
# Chỉ sử dụng Streamlit và thư viện chuẩn của Python
# ============================================================

st.set_page_config(
    page_title="SAVORA 5.0 | Ngân hàng số mô phỏng",
    page_icon=":material/diamond:",
    layout="wide",
    initial_sidebar_state="expanded"
)

# ============================================================
# 1. GIAO DIỆN FINTECH (Be Vietnam Pro, tương phản cao, 1 tông nhấn)
#    Nền: #F4F7FA | Card: #FFFFFF | Chữ: #0F172A | Phụ: #475569
#    Nhấn chính: #15803D (Xanh lá) | Nền chọn: #DCFCE7
# ============================================================

st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Be+Vietnam+Pro:wght@400;500;600;700;800&display=swap');

html, body, [class*="css"], .stApp, button, input, select, textarea {
    font-family: 'Be Vietnam Pro', -apple-system, BlinkMacSystemFont, "Segoe UI", sans-serif !important;
}

/* Đảm bảo nền sáng & chữ đậm tương phản tốt ngay cả khi máy bật Dark Mode */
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

/* Văn bản & nhãn widget luôn rõ nét */
h1, h2, h3, h4 {
    color: #0F172A !important;
    font-weight: 700 !important;
    letter-spacing: -0.02em;
}
[data-testid="stMarkdownContainer"] p,
[data-testid="stMarkdownContainer"] li,
[data-testid="stWidgetLabel"] p,
[data-testid="stCheckbox"] p,
[data-testid="stToggle"] p {
    color: #0F172A;
}
[data-testid="stCaptionContainer"] p {
    color: #475569;
}

/* Sidebar cố định 270px */
section[data-testid="stSidebar"] {
    background-color: #FFFFFF;
    border-right: 1px solid #E2E8F0;
    width: 270px !important;
    min-width: 270px !important;
    max-width: 270px !important;
}
section[data-testid="stSidebar"] > div {
    padding-top: 1.1rem;
    padding-left: 0.75rem;
    padding-right: 0.75rem;
}

/* Logo thương hiệu SAVORA */
.sidebar-brand {
    display: flex;
    align-items: center;
    gap: 10px;
    margin-bottom: 4px;
    padding-left: 4px;
}
.sidebar-brand-title {
    font-size: 21px;
    font-weight: 800;
    color: #0F172A;
    letter-spacing: -0.4px;
}
.sidebar-brand-ver {
    font-size: 11px;
    font-weight: 700;
    color: #15803D;
    background: #DCFCE7;
    padding: 2px 7px;
    border-radius: 999px;
}
.sidebar-brand-sub {
    font-size: 12px;
    color: #64748B;
    margin-bottom: 14px;
    padding-left: 4px;
}

/* Tiêu đề nhóm trong Sidebar */
.nav-section-header {
    display: flex;
    align-items: center;
    justify-content: space-between;
    font-size: 13px;
    font-weight: 700;
    color: #1E293B;
    padding: 6px 8px 6px 6px;
    margin-top: 2px;
}

/* Vùng nền xám cực nhạt gom nhóm các mục con trong Sidebar */
section[data-testid="stSidebar"] [data-testid="stVerticalBlockBorderWrapper"] {
    background-color: #F8FAFC !important;
    border: 1px solid #F1F5F9 !important;
    border-radius: 14px !important;
    padding: 6px !important;
    box-shadow: none !important;
}
section[data-testid="stSidebar"] [data-testid="stVerticalBlockBorderWrapper"] > div {
    padding: 0 !important;
    gap: 2px !important;
}

/* Nhãn phân khu nhẹ trong Sidebar */
.nav-group-label {
    font-size: 11px;
    font-weight: 700;
    letter-spacing: 0.06em;
    text-transform: uppercase;
    color: #94A3B8;
    padding: 8px 6px 4px 6px;
}

/* Nhóm danh mục xổ ra / rút vào trong Sidebar (st.expander) */
section[data-testid="stSidebar"] [data-testid="stExpander"] {
    background-color: #F8FAFC !important;
    border: 1px solid #E2E8F0 !important;
    border-radius: 12px !important;
    box-shadow: none !important;
    margin-bottom: 4px !important;
    overflow: hidden;
}
section[data-testid="stSidebar"] [data-testid="stExpander"] details {
    border: none !important;
}
section[data-testid="stSidebar"] [data-testid="stExpander"] summary {
    padding: 8px 10px !important;
    min-height: 38px !important;
    background-color: transparent !important;
    transition: background-color 0.15s ease;
}
section[data-testid="stSidebar"] [data-testid="stExpander"] summary:hover {
    background-color: #EEF2F6 !important;
}
section[data-testid="stSidebar"] [data-testid="stExpander"] summary p {
    font-size: 13px !important;
    font-weight: 700 !important;
    color: #1E293B !important;
    margin: 0 !important;
}
section[data-testid="stSidebar"] [data-testid="stExpanderDetails"] {
    padding: 2px 6px 8px 6px !important;
}
section[data-testid="stSidebar"] [data-testid="stExpanderDetails"] > div {
    gap: 2px !important;
}

/* Tóm tắt cài đặt hiện tại ở chân Sidebar */
.sidebar-meta-pill {
    display: flex;
    align-items: center;
    justify-content: center;
    gap: 6px;
    background: #F8FAFC;
    border: 1px solid #E2E8F0;
    border-radius: 999px;
    padding: 5px 10px;
    font-size: 12px;
    font-weight: 600;
    color: #475569;
    margin-top: 4px;
}

/* Sidebar Navigation: Chống xuống hàng tuyệt đối (nowrap) */
[class*="st-key-nav_item_"] button,
[class*="st-key-nav_active_"] button {
    border: none !important;
    box-shadow: none !important;
    border-radius: 10px !important;
    justify-content: flex-start !important;
    padding: 7px 10px !important;
    min-height: 38px !important;
    white-space: nowrap !important;
    flex-wrap: nowrap !important;
    overflow: hidden !important;
    transition: background-color 0.15s ease !important;
}
[class*="st-key-nav_item_"] button > div,
[class*="st-key-nav_active_"] button > div {
    display: flex !important;
    align-items: center !important;
    flex-wrap: nowrap !important;
    white-space: nowrap !important;
    overflow: hidden !important;
    width: 100% !important;
    gap: 6px !important;
}
[class*="st-key-nav_item_"] button p,
[class*="st-key-nav_active_"] button p {
    font-size: 13px !important;
    white-space: nowrap !important;
    overflow: hidden !important;
    text-overflow: ellipsis !important;
    margin: 0 !important;
    line-height: 1.3 !important;
}

/* Mục KHÔNG được chọn */
[class*="st-key-nav_item_"] button {
    background-color: transparent !important;
}
[class*="st-key-nav_item_"] button:hover {
    background-color: #EEF2F6 !important;
    transform: none !important;
}
[class*="st-key-nav_item_"] button p,
[class*="st-key-nav_item_"] button span {
    color: #1E293B !important;
    font-weight: 500 !important;
}

/* Mục ĐANG ĐƯỢC CHỌN */
[class*="st-key-nav_active_"] button {
    background-color: #DCFCE7 !important;
}
[class*="st-key-nav_active_"] button:hover {
    background-color: #DCFCE7 !important;
    transform: none !important;
}
[class*="st-key-nav_active_"] button p,
[class*="st-key-nav_active_"] button span {
    color: #15803D !important;
    font-weight: 700 !important;
}

/* Nút Demo ở Sidebar */
[class*="st-key-demo_load_sb"] button {
    background-color: #15803D !important;
    border: 1px solid #15803D !important;
    border-radius: 10px !important;
    min-height: 38px !important;
    white-space: nowrap !important;
}
[class*="st-key-demo_load_sb"] button:hover {
    background-color: #166534 !important;
    border-color: #166534 !important;
}
[class*="st-key-demo_load_sb"] button p,
[class*="st-key-demo_load_sb"] button span {
    color: #FFFFFF !important;
    font-size: 13px !important;
    font-weight: 600 !important;
}
[class*="st-key-demo_reset_sb"] button {
    background-color: #FFFFFF !important;
    border: 1px solid #CBD5E1 !important;
    border-radius: 10px !important;
    min-height: 38px !important;
    white-space: nowrap !important;
}
[class*="st-key-demo_reset_sb"] button:hover {
    background-color: #F8FAFC !important;
    border-color: #94A3B8 !important;
}
[class*="st-key-demo_reset_sb"] button p,
[class*="st-key-demo_reset_sb"] button span {
    color: #334155 !important;
    font-size: 13px !important;
    font-weight: 600 !important;
}

/* Tabs hiện đại kiểu Fintech */
.stTabs [data-baseweb="tab-list"] {
    gap: 6px;
    background: #FFFFFF;
    border: 1px solid #E2E8F0;
    border-radius: 14px;
    padding: 5px;
    margin-bottom: 16px;
}
.stTabs [data-baseweb="tab"] {
    height: 40px;
    border-radius: 10px;
    padding: 0 16px;
    color: #475569;
    font-weight: 600;
    font-size: 13.5px;
    border: none !important;
    background: transparent;
}
.stTabs [data-baseweb="tab"]:hover {
    background: #F1F5F9;
    color: #0F172A;
}
.stTabs [aria-selected="true"] {
    background: #DCFCE7 !important;
    color: #15803D !important;
    font-weight: 700 !important;
}
.stTabs [data-baseweb="tab-highlight"],
.stTabs [data-baseweb="tab-border"] {
    display: none !important;
}

/* Nút chọn nhanh mệnh giá (Preset Chips) */
[class*="st-key-chip_"] button {
    min-height: 30px !important;
    padding: 2px 8px !important;
    border-radius: 999px !important;
    border: 1px solid #CBD5E1 !important;
    background: #F8FAFC !important;
    box-shadow: none !important;
}
[class*="st-key-chip_"] button:hover {
    border-color: #15803D !important;
    background: #ECFDF5 !important;
    transform: none !important;
}
[class*="st-key-chip_"] button p {
    font-size: 12px !important;
    font-weight: 600 !important;
    color: #334155 !important;
    white-space: nowrap !important;
}
[class*="st-key-chip_"] button:hover p {
    color: #15803D !important;
}

/* Phân cấp tiêu đề khu vực nội dung */
.section-title {
    font-size: 18px;
    font-weight: 700;
    color: #0F172A;
    margin: 24px 0 12px 0;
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
    margin-bottom: 14px;
}

/* Card, Form & Container có viền ở nội dung chính */
section.main [data-testid="stMetric"],
section[data-testid="stMain"] [data-testid="stMetric"],
section.main [data-testid="stForm"],
section[data-testid="stMain"] [data-testid="stForm"],
section.main [data-testid="stExpander"],
section[data-testid="stMain"] [data-testid="stExpander"],
section.main [data-testid="stVerticalBlockBorderWrapper"],
section[data-testid="stMain"] [data-testid="stVerticalBlockBorderWrapper"] {
    background: #FFFFFF;
    border: 1px solid #E2E8F0 !important;
    border-radius: 14px !important;
    box-shadow: 0 2px 8px rgba(15, 23, 42, 0.03);
}
[data-testid="stMetric"], [data-testid="stForm"] {
    padding: 16px 18px;
}
[data-testid="stMetricLabel"] p {
    color: #64748B;
    font-size: 13px;
    font-weight: 500;
}
[data-testid="stMetricValue"] {
    color: #0F172A;
    font-weight: 700;
    font-size: 1.4rem;
}

/* Input & Selectbox */
.stTextInput input, .stNumberInput input, .stDateInput input {
    background: #FFFFFF;
    color: #0F172A;
    -webkit-text-fill-color: #0F172A;
    border-radius: 10px;
}

/* Nút bấm chuẩn ở nội dung chính */
section.main .stButton button,
section[data-testid="stMain"] .stButton button,
.stDownloadButton button,
.stFormSubmitButton button {
    background: #FFFFFF;
    border: 1px solid #CBD5E1;
    border-radius: 12px;
    transition: all 0.18s ease;
    box-shadow: 0 1px 3px rgba(15, 23, 42, 0.03);
}
section.main .stButton button:hover,
section[data-testid="stMain"] .stButton button:hover,
.stDownloadButton button:hover {
    border-color: #15803D;
    background: #F8FAFC;
    transform: translateY(-1px);
}
section.main .stButton button p,
section[data-testid="stMain"] .stButton button p,
.stDownloadButton button p,
.stFormSubmitButton button p {
    color: #0F172A !important;
    font-weight: 600;
    font-size: 14px;
}
section.main .stButton button[kind="primary"],
section[data-testid="stMain"] .stButton button[kind="primary"],
.stFormSubmitButton button[kind="primary"] {
    background: #15803D;
    border-color: #15803D;
}
section.main .stButton button[kind="primary"]:hover,
section[data-testid="stMain"] .stButton button[kind="primary"]:hover {
    background: #166534;
    border-color: #166534;
}
section.main .stButton button[kind="primary"] p,
section[data-testid="stMain"] .stButton button[kind="primary"] p,
.stFormSubmitButton button[kind="primary"] p {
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
    margin-bottom: 12px;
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
    color: rgba(255, 255, 255, 0.88);
    margin-bottom: 12px;
}
.hero-amount {
    font-size: 32px;
    font-weight: 800;
    letter-spacing: 0.4px;
    color: #FFFFFF;
}
.hero-sub-row {
    display: flex;
    flex-wrap: wrap;
    gap: 24px;
    margin-top: 12px;
    font-size: 13px;
    color: rgba(255, 255, 255, 0.92);
}
.hero-svg-bg {
    position: absolute;
    right: 0;
    bottom: 0;
    height: 100%;
    width: 48%;
    opacity: 0.24;
    z-index: 1;
    pointer-events: none;
}

/* Badge trạng thái màu */
.status-badge {
    display: inline-flex;
    align-items: center;
    gap: 6px;
    padding: 3px 10px;
    border-radius: 999px;
    font-size: 12px;
    font-weight: 700;
    white-space: nowrap;
}
.badge-dot {
    width: 7px;
    height: 7px;
    border-radius: 50%;
    display: inline-block;
}
.badge-active { background: #DCFCE7; color: #15803D; }
.badge-active .badge-dot { background: #16A34A; }
.badge-soon { background: #FEF3C7; color: #B45309; }
.badge-soon .badge-dot { background: #F59E0B; }
.badge-matured { background: #F1F5F9; color: #475569; }
.badge-matured .badge-dot { background: #64748B; }
.badge-danger { background: #FEE2E2; color: #B91C1C; }
.badge-danger .badge-dot { background: #DC2626; }
.badge-info { background: #ECFDF5; color: #047857; }
.badge-info .badge-dot { background: #10B981; }

/* Thẻ sổ tiết kiệm trực quan (Passbook Card) */
.book-card {
    background: #FFFFFF;
    border: 1px solid #E2E8F0;
    border-radius: 16px;
    padding: 18px 20px;
    box-shadow: 0 2px 10px rgba(15, 23, 42, 0.04);
    margin-bottom: 12px;
    transition: border-color 0.18s ease;
}
.book-card:hover {
    border-color: #86EFAC;
}
.book-top {
    display: flex;
    justify-content: space-between;
    align-items: flex-start;
    gap: 10px;
    margin-bottom: 10px;
}
.book-name {
    font-size: 15.5px;
    font-weight: 700;
    color: #0F172A;
    line-height: 1.3;
}
.book-meta {
    font-size: 12px;
    color: #64748B;
    margin-top: 3px;
}
.book-grid {
    display: grid;
    grid-template-columns: repeat(3, 1fr);
    gap: 10px;
    padding: 12px 0;
    border-top: 1px dashed #E2E8F0;
    border-bottom: 1px dashed #E2E8F0;
    margin-bottom: 10px;
}
.book-k {
    font-size: 11.5px;
    color: #64748B;
    margin-bottom: 2px;
}
.book-v {
    font-size: 14.5px;
    font-weight: 700;
    color: #0F172A;
}
.book-v-green {
    color: #15803D;
}
.book-prog-bar {
    width: 100%;
    height: 7px;
    border-radius: 999px;
    background: #E2E8F0;
    overflow: hidden;
    margin: 6px 0;
}
.book-prog-fill {
    height: 100%;
    border-radius: 999px;
    background: linear-gradient(90deg, #15803D, #22C55E);
}
.book-foot {
    display: flex;
    justify-content: space-between;
    font-size: 12px;
    color: #475569;
}

/* Nút lối tắt Chức năng ưa thích */
[class*="st-key-tat_"] button {
    min-height: 64px;
    border-radius: 14px !important;
    border: 1px solid #E2E8F0 !important;
    background: #FFFFFF !important;
    box-shadow: 0 2px 8px rgba(15, 23, 42, 0.03) !important;
    justify-content: flex-start !important;
    padding: 0 18px !important;
    white-space: nowrap !important;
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
    padding: 16px 18px;
    display: flex;
    align-items: center;
    justify-content: space-between;
    box-shadow: 0 2px 8px rgba(15, 23, 42, 0.03);
    min-height: 92px;
    margin-bottom: 8px;
}
.stat-left {
    display: flex;
    align-items: center;
    gap: 12px;
}
.stat-icon {
    width: 42px;
    height: 42px;
    border-radius: 12px;
    background: #ECFDF5;
    color: #15803D;
    display: flex;
    align-items: center;
    justify-content: center;
    font-size: 19px;
    flex-shrink: 0;
}
.stat-label {
    font-size: 12.5px;
    color: #64748B;
    font-weight: 500;
    margin-bottom: 3px;
}
.stat-value {
    font-size: 19px;
    font-weight: 800;
    color: #0F172A;
}
.stat-sub {
    font-size: 11.5px;
    color: #15803D;
    font-weight: 600;
    margin-top: 2px;
}

/* Empty state */
.empty-box {
    background: #FFFFFF;
    border: 1px solid #E2E8F0;
    border-radius: 16px;
    padding: 32px 20px 22px 20px;
    text-align: center;
    box-shadow: 0 2px 8px rgba(15, 23, 42, 0.03);
}
.empty-icon {
    width: 46px;
    height: 46px;
    border-radius: 50%;
    background: #ECFDF5;
    color: #15803D;
    display: inline-flex;
    align-items: center;
    justify-content: center;
    font-size: 21px;
    margin-bottom: 10px;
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
    padding: 9px 14px;
    margin: -4px 0 10px 0;
}
.money-value {
    font-size: 15.5px;
    font-weight: 700;
    color: #15803D;
}
.money-note {
    font-size: 12px;
    color: #334155;
    margin-top: 2px;
}

/* Thẻ mục tiêu tiết kiệm */
.goal-header {
    display: flex;
    justify-content: space-between;
    align-items: center;
    gap: 8px;
    margin-bottom: 8px;
}
.goal-name {
    font-size: 15px;
    font-weight: 700;
    color: #0F172A;
}
.goal-pct {
    font-size: 14px;
    font-weight: 700;
    color: #15803D;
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
        font-size: 16.5px;
    }
    .book-grid {
        grid-template-columns: 1fr;
    }
}
/* Mọi ô/nút nền xanh: chữ và biểu tượng luôn màu trắng */
html body .stApp button[data-testid^="stBaseButton-primary"],
html body .stApp button[kind^="primary"],
html body .stApp [class*="st-key-demo_load_sb"] button {
    background: #15803D !important;
    border-color: #15803D !important;
}
html body .stApp button[data-testid^="stBaseButton-primary"] *,
html body .stApp button[kind^="primary"] *,
html body .stApp [class*="st-key-demo_load_sb"] button *,
html body .stApp .hero-balance * {
    color: #FFFFFF !important;
    -webkit-text-fill-color: #FFFFFF !important;
}
</style>
""", unsafe_allow_html=True)

# ============================================================
# ICON LUCIDE NHÚNG NỘI BỘ (SVG Data URI - chạy offline 100%)
# ============================================================
SVG_PATHS = {
    "gem": '<path d="M6 3h12l4 6-10 13L2 9Z"/><path d="M11 3 8 9l4 13 4-13-3-6"/><path d="M2 9h20"/>',
    "panel-left": '<rect width="18" height="18" x="3" y="3" rx="2"/><path d="M9 3v18"/>',
    "house": '<path d="M15 21v-8a1 1 0 0 0-1-1h-4a1 1 0 0 0-1 1v8"/><path d="M3 10a2 2 0 0 1 .709-1.528l7-5.999a2 2 0 0 1 2.582 0l7 5.999A2 2 0 0 1 21 10v9a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2z"/>',
    "layers": '<path d="m12.83 2.18a2 2 0 0 0-1.66 0L2.6 6.08a1 1 0 0 0 0 1.83l8.58 3.91a2 2 0 0 0 1.66 0l8.58-3.9a1 1 0 0 0 0-1.83Z"/><path d="m22 17.65-9.17 4.16a2 2 0 0 1-1.66 0L2 17.65"/><path d="m22 12.65-9.17 4.16a2 2 0 0 1-1.66 0L2 12.65"/>',
    "landmark": '<line x1="3" x2="21" y1="22" y2="22"/><line x1="6" x2="6" y1="18" y2="11"/><line x1="10" x2="10" y1="18" y2="11"/><line x1="14" x2="14" y1="18" y2="11"/><line x1="18" x2="18" y1="18" y2="11"/><polygon points="12 2 20 7 4 7"/>',
    "piggy-bank": '<path d="M19 5c-1.5 0-2.8 1.4-3 2-3.5-1.5-11-.3-11 5 0 1.8 0 3 2 4.5V20h4v-2h3v2h4v-4c1-.5 1.7-1 2-2h2v-4h-2c0-1-.5-1.5-1-2V5z"/><path d="M2 9v1c0 1.1.9 2 2 2h1"/><path d="M16 11h.01"/>',
    "calendar-days": '<path d="M8 2v4"/><path d="M16 2v4"/><rect width="18" height="18" x="3" y="4" rx="2"/><path d="M3 10h18"/><path d="M8 14h.01"/><path d="M12 14h.01"/><path d="M16 14h.01"/><path d="M8 18h.01"/><path d="M12 18h.01"/><path d="M16 18h.01"/>',
    "chart-no-axes-column-increasing": '<line x1="12" x2="12" y1="20" y2="10"/><line x1="18" x2="18" y1="20" y2="4"/><line x1="6" x2="6" y1="20" y2="16"/>',
    "target": '<circle cx="12" cy="12" r="10"/><circle cx="12" cy="12" r="6"/><circle cx="12" cy="12" r="2"/>',
    "arrow-left-right": '<path d="M8 3 4 7l4 4"/><path d="M4 7h16"/><path d="m16 21 4-4-4-4"/><path d="M20 17H4"/>',
    "file-chart-column": '<path d="M15 2H6a2 2 0 0 0-2 2v16a2 2 0 0 0 2 2h12a2 2 0 0 0 2-2V7Z"/><path d="M14 2v4a2 2 0 0 0 2 2h4"/><path d="M8 18v-1"/><path d="M12 18v-6"/><path d="M16 18v-3"/>',
    "database": '<ellipse cx="12" cy="5" rx="9" ry="3"/><path d="M3 5V19A9 3 0 0 0 21 19V5"/><path d="M3 12A9 3 0 0 0 21 12"/>',
    "refresh-cw": '<path d="M3 12a9 9 0 0 1 9-9 9.75 9.75 0 0 1 6.74 2.74L21 8"/><path d="M21 3v5h-5"/><path d="M21 12a9 9 0 0 1-9 9 9.75 9.75 0 0 1-6.74-2.74L3 16"/><path d="M8 16H3v5"/>',
    "languages": '<path d="m5 8 6 6"/><path d="m4 14 6-6 2-3"/><path d="M2 5h12"/><path d="M7 2h1"/><path d="m22 22-5-10-5 10"/><path d="M14 18h6"/>',
    "coins": '<circle cx="8" cy="8" r="6"/><path d="M18.09 10.37A6 6 0 1 1 10.34 18"/><path d="M7 6h1v4"/><path d="m16.71 13.88.7.71-2.82 2.82"/>',
    "percent": '<line x1="19" x2="5" y1="5" y2="19"/><circle cx="6.5" cy="6.5" r="2.5"/><circle cx="17.5" cy="17.5" r="2.5"/>',
    "wallet": '<path d="M19 7V4a1 1 0 0 0-1-1H5a2 2 0 0 0 0 4h15a1 1 0 0 1 1 1v4h-3a2 2 0 0 0 0 4h3a1 1 0 0 0 1-1v-2a1 1 0 0 0-1-1"/><path d="M3 5v14a2 2 0 0 0 2 2h15a1 1 0 0 0 1-1v-4"/>',
    "folder": '<path d="M20 20a2 2 0 0 0 2-2V8a2 2 0 0 0-2-2h-7.9a2 2 0 0 1-1.69-.9L9.6 3.9A2 2 0 0 0 7.93 3H4a2 2 0 0 0-2 2v13a2 2 0 0 0 2 2Z"/>',
    "arrow-right-left": '<path d="m16 3 4 4-4 4"/><path d="M20 7H4"/><path d="m8 21-4-4 4-4"/><path d="M4 17h16"/>',
    "file-text": '<path d="M15 2H6a2 2 0 0 0-2 2v16a2 2 0 0 0 2 2h12a2 2 0 0 0 2-2V7Z"/><path d="M14 2v4a2 2 0 0 0 2 2h4"/><path d="M10 9H8"/><path d="M16 13H8"/><path d="M16 17H8"/>',
    "sparkles": '<path d="M9.937 15.5A2 2 0 0 0 8.5 14.063l-6.135-1.582a.5.5 0 0 1 0-.962L8.5 9.936A2 2 0 0 0 9.937 8.5l1.582-6.135a.5.5 0 0 1 .963 0L14.063 8.5A2 2 0 0 0 15.5 9.937l6.135 1.581a.5.5 0 0 1 0 .964L15.5 14.063a2 2 0 0 0-1.437 1.437l-1.582 6.135a.5.5 0 0 1-.963 0z"/><path d="M20 3v4"/><path d="M22 5h-4"/><path d="M4 17v2"/><path d="M5 18H3"/>',
    "trending-up": '<polyline points="22 7 13.5 15.5 8.5 10.5 2 17"/><polyline points="16 7 22 7 22 13"/>',
    "pencil": '<path d="M21.174 6.812a1 1 0 0 0-3.986-3.987L3.842 16.174a2 2 0 0 0-.5.83l-1.321 4.352a.5.5 0 0 0 .623.622l4.353-1.32a2 2 0 0 0 .83-.497z"/><path d="m15 5 4 4"/>',
}

MA_TRANG = {
    "Tổng quan": ("tongquan", "house"),
    "Tiết kiệm có kỳ hạn": ("ckh", "layers"),
    "Tiết kiệm không kỳ hạn": ("kkh", "landmark"),
    "Tiết kiệm tích lũy": ("tichluy", "piggy-bank"),
    "Lịch đáo hạn": ("daohan", "calendar-days"),
    "So sánh tiết kiệm": ("sosanh", "chart-no-axes-column-increasing"),
    "Mục tiêu tiết kiệm": ("muctieu", "target"),
    "Quy đổi ngoại tệ": ("ngoaite", "arrow-left-right"),
    "Báo cáo tài chính": ("baocao", "file-chart-column"),
}


def icon(ten, co):
    return f'<span class="lc lc-{ten}" style="width:{co}px;height:{co}px" aria-hidden="true"></span>'


def tao_css_icon():
    css = []
    for ten, noi_dung in SVG_PATHS.items():
        svg = (
            '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24" '
            'fill="none" stroke="#000" stroke-width="2" stroke-linecap="round" '
            f'stroke-linejoin="round">{noi_dung}</svg>'
        )
        uri = f"data:image/svg+xml;utf8,{quote(svg, safe='')}"
        css.append(f':root {{ --lc-{ten}: url("{uri}"); }} .lc-{ten} {{ --i: var(--lc-{ten}); }}')

    css.append(""".lc, [class*="st-key-"] button::before, .st-key-ngon_ngu label::before {
        display: inline-block; flex: 0 0 auto; background-color: currentColor;
        -webkit-mask: var(--i) center / contain no-repeat; mask: var(--i) center / contain no-repeat;
    }
    .lc { vertical-align: -3px; }""")

    def nut(khoa, ten, co, mau):
        css.append(
            f'html body .stApp [class*="st-key-{khoa}"] button::before {{ content: ""; '
            f'--i: var(--lc-{ten}); width: {co}px; height: {co}px; '
            f'margin-right: 8px; background-color: {mau}; }}'
        )

    for ma, ten in MA_TRANG.values():
        nut(f"nav_item_{ma}", ten, 17, "#475569")
        nut(f"nav_active_{ma}", ten, 17, "#166534")
        nut(f"tat_{ma}", ten, 21, "#15803D")
    nut("demo_load_sb", "database", 17, "#FFFFFF")
    nut("demo_load_ov", "database", 17, "#FFFFFF")
    nut("demo_load_mat", "database", 17, "#FFFFFF")
    nut("demo_reset_sb", "refresh-cw", 17, "#475569")
    css.append('[class*="st-key-nav_"] button > div { width: auto !important; }')
    css.append(
        '.st-key-ngon_ngu label::before { content: ""; --i: var(--lc-languages); '
        'width: 16px; height: 16px; margin-right: 6px; color: #475569; }'
    )
    css.append('.nav-title { display: flex; align-items: center; gap: 8px; }')
    return "<style>" + "\n".join(css) + "</style>"


st.markdown(tao_css_icon(), unsafe_allow_html=True)

MAU_BIEU_DO = "#15803D"
MAU_BIEU_DO_PHU = "#86EFAC"

# ============================================================
# 2. DỮ LIỆU MẶC ĐỊNH & KHỞI TẠO SESSION STATE
# ============================================================

LAI_SUAT_MAU = {
    1: 2.0, 2: 2.5, 3: 3.5, 6: 4.5, 9: 4.8,
    12: 5.5, 18: 5.6, 24: 5.8, 36: 5.9
}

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

MAC_DINH_STATE = {
    "trang": "Tổng quan",
    "ngon_ngu": "vi",
    "_ma_tien_truoc": "VND",
    "hien_so_du": False,
    "lam_phat_gia_dinh": 3.5,     # Tỷ lệ lạm phát giả định (%/năm)
    "thong_bao_demo": None,
    "bo_dem_id": 1,
    "danh_sach_so": [],           # Nhiều sổ tiết kiệm có kỳ hạn
    "so_xem_truoc": None,         # Kết quả xem trước trước khi lưu
    "danh_sach_tich_luy": [],     # Nhiều sổ tiết kiệm tích lũy gửi góp (DCA)
    "tl_xem_truoc": None,         # Kết quả xem trước sổ tích lũy
    "giao_dich": [],              # Giao dịch của tài khoản không kỳ hạn
    "thay_doi_lai_suat": [],      # Lịch sử thay đổi lãi suất không kỳ hạn
    "kkh_tham_so": {
        "tien_goc": 50_000_000.0,
        "lai_suat": 0.5,
        "ngay_bat_dau": date.today(),
        "so_thang": 12
    },
    "ket_qua_khong_ky_han": None,
    "kkh_can_tinh_lai": False,    # Đánh dấu kết quả KKH cũ chưa cập nhật
    "ket_qua_so_sanh": None,
    "danh_sach_muc_tieu": [],     # Nhiều mục tiêu tiết kiệm
    "ty_gia": {m: t["ty_gia"] for m, t in NGOAI_TE.items()},
}

for khoa, gia_tri in MAC_DINH_STATE.items():
    if khoa not in st.session_state:
        st.session_state[khoa] = gia_tri

# Giữ trạng thái "Hiện số dư" khi chuyển trang
st.session_state.hien_so_du = st.session_state.hien_so_du

MA_TIEN = "VND"
TY_GIA = 1.0


def tao_id_moi():
    ma = st.session_state.bo_dem_id
    st.session_state.bo_dem_id += 1
    return ma


# ============================================================
# 3. HỆ THỐNG ĐA NGÔN NGỮ (7 NGÔN NGỮ ĐẦY ĐỦ)
#    Thứ tự tuple: (en, zh, ja, ko, fr, es)
# ============================================================

NGON_NGU = {
    "vi": "🇻🇳 Tiếng Việt",
    "en": "🇺🇸 English",
    "zh": "🇨🇳 中文 (简体)",
    "ja": "🇯🇵 日本語",
    "ko": "🇰🇷 한국어",
    "fr": "🇫🇷 Français",
    "es": "🇪🇸 Español",
}

CHI_SO_NN = {"en": 0, "zh": 1, "ja": 2, "ko": 3, "fr": 4, "es": 5}

DICH = {
    # Giả định & Chế độ xem trước
    'Thời điểm góp tiền': ('Contribution timing', '存入时间', '積立のタイミング', '납입 시점', 'Moment du versement', 'Momento del aporte'),
    'Góp cuối tháng': ('End of month', '月末存入', '月末に積立', '월말 납입', 'Fin de mois', 'Fin de mes'),
    'Góp đầu tháng': ('Start of month', '月初存入', '月初に積立', '월초 납입', 'Début de mois', 'Inicio de mes'),
    'Giả định mục tiêu': ('Projection assumptions: the expected return and monthly contribution stay fixed; interest compounds monthly (annual rate / 12). Return fluctuations and changing contributions are not simulated.', '预测假设：预期收益率和每月存入额固定不变；按月复利（年利率/12）。不模拟收益波动或存入额变化。', '予測の前提：想定利回りと毎月の積立額は一定、月次複利（年利/12）。利回りの変動や積立額の変化は考慮しません。', '예측 가정: 예상 수익률과 월 납입액은 고정이며 월 복리(연 이율/12)입니다. 수익률 변동과 납입액 변화는 반영하지 않습니다.', 'Hypothèses : rendement et versement mensuel constants, capitalisation mensuelle (taux annuel / 12). Les variations ne sont pas simulées.', 'Supuestos: rendimiento y aporte mensual constantes, capitalización mensual (tasa anual / 12). No se simulan variaciones.'),
    'Công cụ quy đổi ngoại tệ mô phỏng': ('Simulated currency converter: rates are preset reference values or your own edits, not live market data.', '模拟货币换算工具：汇率为预设参考值或您自行修改的值，并非实时市场数据。', '模擬通貨換算ツール：レートは事前設定値または手動修正値であり、市場の実勢データではありません。', '모의 환율 계산기: 환율은 미리 설정한 참고값 또는 직접 수정한 값이며 실시간 시장 데이터가 아닙니다.', 'Convertisseur simulé : taux de référence prédéfinis ou modifiés par vous, pas des données de marché.', 'Conversor simulado: tasas de referencia predefinidas o editadas por usted, no datos de mercado.'),
    'Đóng chế độ xem trước': ('Close preview', '关闭预览', 'プレビューを閉じる', '미리보기 닫기', 'Fermer l’aperçu', 'Cerrar vista previa'),
    'Đang xem trước (chưa lưu vào danh sách sổ)': ('Preview mode (not yet saved to portfolio)', '预览模式（尚未保存到存单列表）', 'プレビュー中（まだ口座一覧に保存されていません）', '미리보기 모드 (아직 통장 목록에 저장되지 않음)', 'Mode aperçu (non encore enregistré)', 'Vista previa (aún no guardada)'),
    'Thông số đã thay đổi. Vui lòng tính toán lại để cập nhật kết quả.': (
        'Parameters have changed. Please recalculate to update the results.',
        '参数已更改，请重新计算以更新结果。',
        '条件が変更されました。結果を更新するには再計算してください。',
        '조건이 변경되었습니다. 결과를 업데이트하려면 다시 계산해 주세요.',
        'Les paramètres ont changé. Veuillez recalculer pour mettre à jour les résultats.',
        'Los parámetros han cambiado. Vuelva a calcular para actualizar los resultados.'
    ),
    'giao dịch đang nằm ngoài thời gian mô phỏng mới và sẽ không được tính.': (
        'transaction(s) are outside the new simulation period and will be excluded.',
        '笔交易超出新的模拟时间范围，将不参与计算。',
        '件の取引が新しいシミュレーション期間外のため計算対象外です。',
        '건의 거래가 새 시뮬레이션 기간 밖에 있어 계산에서 제외됩니다.',
        'transaction(s) sont hors de la nouvelle période et seront ignorées.',
        'transacción(es) están fuera del nuevo período y se excluirán.'
    ),

    # Menu, Sidebar & Demo
    'Tổng quan': ('Overview', '总览', '概要', '개요', 'Aperçu', 'Resumen'),
    'Tiết kiệm có kỳ hạn': ('Term deposit', '定期存款', '定期預金', '정기예금', 'Dépôt à terme', 'Plazo fijo'),
    'Tiết kiệm không kỳ hạn': ('Demand deposit', '活期存款', '普通預金', '자유입출금', 'Dépôt à vue', 'A la vista'),
    'Tiết kiệm tích lũy': ('Recurring savings', '零存整取', '積立預金', '정기적금', 'Épargne programmée', 'Ahorro recurrente'),
    'Lịch đáo hạn': ('Maturity schedule', '到期日历', '満期予定', '만기 일정', 'Échéancier', 'Vencimientos'),
    'So sánh tiết kiệm': ('Compare savings', '储蓄对比', '預金比較', '예금 비교', 'Comparer', 'Comparar ahorro'),
    'Mục tiêu tiết kiệm': ('Savings goals', '储蓄目标', '貯蓄目標', '저축 목표', 'Objectifs épargne', 'Metas de ahorro'),
    'Quy đổi ngoại tệ': ('Currency converter', '货币换算', '通貨換算', '환율 계산', 'Devises', 'Conversor divisas'),
    'Báo cáo tài chính': ('Financial report', '财务报表', '財務レポート', '재무 보고서', 'Rapport financier', 'Informe financiero'),
    'Danh mục': ('Categories', '菜单目录', 'メニュー', '카테고리', 'Catégories', 'Categorías'),
    'Sản phẩm tiết kiệm': ('Savings products', '储蓄产品', '預金商品', '저축 상품', 'Produits d’épargne', 'Productos de ahorro'),
    'Kế hoạch & Phân tích': ('Planning & Analysis', '规划与分析', '計画・分析', '계획 및 분석', 'Planification & Analyse', 'Planificación y análisis'),
    'Công cụ & Báo cáo': ('Tools & Reports', '工具与报表', 'ツール・レポート', '도구 및 보고서', 'Outils & Rapports', 'Herramientas e informes'),
    'Cài đặt': ('Settings', '设置', '設定', '설정', 'Paramètres', 'Configuración'),
    'Chế độ demo': ('Demo mode', '演示模式', 'デモモード', '데모 모드', 'Mode démo', 'Modo demo'),
    'Nạp dữ liệu mẫu': ('Load sample data', '加载示例数据', 'サンプルを読込', '샘플 데이터 로드', 'Charger exemples', 'Cargar datos demo'),
    'Đặt lại dữ liệu': ('Reset data', '重置数据', 'データをリセット', '데이터 초기화', 'Réinitialiser', 'Restablecer datos'),
    'Đã nạp dữ liệu mẫu thành công!': ('Sample data loaded!', '示例数据加载成功！', 'サンプルデータを読み込みました！', '샘플 데이터를 불러왔습니다!', 'Données d’exemple chargées !', '¡Datos de muestra cargados!'),
    'Đã đặt lại toàn bộ dữ liệu.': ('All data has been reset.', '已重置所有数据。', 'すべてのデータをリセットしました。', '모든 데이터가 초기화되었습니다.', 'Toutes les données ont été réinitialisées.', 'Todos los datos se han restablecido.'),
    'Loại tiền tệ': ('Currency', '货币单位', '通貨', '통화', 'Devise', 'Moneda'),
    'Lạm phát giả định (%/năm)': ('Assumed inflation (%/year)', '假设通胀率 (%/年)', '想定インフレ率 (%/年)', '가정 물가상승률 (%/년)', 'Inflation supposée (%/an)', 'Inflación supuesta (%/año)'),
    'Nền tảng mô phỏng tiết kiệm cá nhân': ('Personal savings simulator', '个人储蓄模拟平台', '個人貯蓄シミュレーター', '개인 저축 시뮬레이터', 'Simulateur d’épargne', 'Simulador de ahorro'),
    'Tỷ giá tham khảo (mô phỏng), không kết nối trực tuyến.': ('Reference rate (simulated), not live online.', '参考汇率（模拟），未联网实时更新。', '参考レート（模擬）、オンライン未接続。', '참고 환율(모의), 실시간 연동 아님.', 'Taux indicatif (simulé), hors ligne.', 'Tasa de referencia (simulada), sin conexión.'),
    'Phiên bản SAVORA 5.0': ('SAVORA version 5.0', 'SAVORA 5.0 版本', 'SAVORA バージョン 5.0', 'SAVORA 버전 5.0', 'Version SAVORA 5.0', 'Versión SAVORA 5.0'),
    'tháng': ('months', '个月', 'か月', '개월', 'mois', 'meses'),
    'ngày': ('days', '天', '日', '일', 'jours', 'días'),

    # Trạng thái sổ & Tên mẫu
    'Đang hoạt động': ('Active', '进行中', '運用中', '진행 중', 'Actif', 'Activo'),
    'Sắp đáo hạn': ('Maturing soon', '即将到期', '満期ま近', '만기 임박', 'Échéance proche', 'Próximo a vencer'),
    'Đã đáo hạn': ('Matured', '已到期', '満期済', '만기 완료', 'Échu', 'Vencido'),
    'Tất cả': ('All', '全部', 'すべて', '전체', 'Tous', 'Todos'),
    'Đã đạt mục tiêu': ('Goal reached', '已达成目标', '目標達成', '목표 달성', 'Objectif atteint', 'Meta alcanzada'),
    'Đang tích lũy': ('In progress', '积累中', '積立中', '진행 중', 'En cours', 'En progreso'),
    'Sổ tích lũy 12 tháng': ('12-Month Accumulation Book', '12个月积累存单', '12か月積立定期', '12개월 적립 예금', 'Livret 12 mois', 'Depósito 12 meses'),
    'Sổ dự phòng 6 tháng': ('6-Month Emergency Book', '6个月应急存单', '6か月予備定期', '6개월 비상금 예금', 'Livret urgence 6 mois', 'Fondo reserva 6 meses'),
    'Sổ nhận lãi hàng tháng': ('Monthly Income Book', '按月付息存单', '毎月利払定期', '매월 이자 수령 예금', 'Livret revenus mensuels', 'Depósito renta mensual'),
    'Tích lũy du lịch 12 tháng': ('12-Month Travel DCA', '12个月旅游定投', '12か月旅行積立', '12개월 여행 적금', 'Épargne voyage 12 mois', 'Ahorro viaje 12 meses'),
    'Tích lũy học phí 24 tháng': ('24-Month Tuition DCA', '24个月学费定投', '24か月学費積立', '24개월 학비 적금', 'Épargne études 24 mois', 'Ahorro estudios 24 meses'),
    'Quỹ dự phòng khẩn cấp': ('Emergency Fund', '应急备用基金', '緊急予備資金', '비상금 펀드', 'Fonds d’urgence', 'Fondo de emergencia'),
    'Mua thiết bị học tập': ('Study Equipment Fund', '学习设备基金', '学習機器購入資金', '학습 장비 마련', 'Équipement d’étude', 'Equipo de estudio'),

    # Tabs & Chỉnh sửa trực tiếp
    'Danh sách sổ & Thẻ trực quan': ('Portfolio & Visual Cards', '存单列表与卡片', '口座一覧・カード', '통장 목록 및 카드', 'Portefeuille & Cartes', 'Cartera y tarjetas'),
    'Tạo mới & Chỉnh sửa sổ': ('Create & Edit Book', '新建与编辑存单', '作成・編集', '통장 생성 및 수정', 'Créer & Modifier', 'Crear y editar'),
    'Chi tiết sổ & Rút trước hạn': ('Details & Early Withdrawal', '详情与提前支取', '詳細・中途解約', '상세 및 중도 해지', 'Détails & Retrait anticipé', 'Detalles y retiro anticipado'),
    'Chỉnh sửa sổ đang có': ('Edit existing book', '编辑现有存单', '既存口座を編集', '기존 통장 수정', 'Modifier un livret existant', 'Editar depósito existente'),
    'Chọn sổ cần chỉnh sửa': ('Select book to edit', '选择要编辑的存单', '編集する口座を選択', '수정할 통장 선택', 'Choisir le livret à modifier', 'Seleccionar depósito a editar'),
    'Cập nhật sổ tiết kiệm': ('Update savings book', '更新定期存单', '口座を更新', '통장 업데이트', 'Mettre à jour le livret', 'Actualizar depósito'),
    'Đã cập nhật sổ tiết kiệm!': ('Savings book updated!', '定期存单已更新！', '定期口座を更新しました！', '정기예금 통장이 수정되었습니다!', 'Livret mis à jour !', '¡Depósito actualizado!'),
    'Đã xóa sổ tiết kiệm.': ('Savings book deleted.', '已删除存单。', '口座を削除しました。', '통장이 삭제되었습니다.', 'Livret supprimé.', 'Depósito eliminado.'),
    'Thiết lập & Kết quả': ('Setup & Results', '设置与结果', '設定と結果', '설정 및 결과', 'Paramètres & Résultats', 'Configuración y resultados'),
    'Tổng hợp danh mục': ('Portfolio Summary', '资产组合汇总', 'ポートフォリオ集計', '포트폴리오 요약', 'Résumé du portefeuille', 'Resumen de cartera'),

    # Tiết kiệm tích lũy (DCA)
    'Mô phỏng gửi góp đều đặn hàng tháng (DCA), tính lãi theo số ngày thực tế / 365.': (
        'Simulate recurring monthly contributions (DCA) with daily actual/365 interest calculation.',
        '模拟每月定期定额存款（DCA），按实际天数/365计息。',
        '毎月の定額積立（DCA）を実日数/365基準でシミュレーションします。',
        '매월 정기 적립(DCA)을 실제 일수/365 기준으로 시뮬레이션합니다.',
        'Simulez des versements mensuels réguliers (DCA) avec intérêts calculés sur base réelle/365.',
        'Simula aportes mensuales recurrentes (DCA) con cálculo de interés real/365.'
    ),
    'Danh sách sổ tích lũy': ('Recurring books', '定投存单列表', '積立口座一覧', '적금 통장 목록', 'Livrets programmés', 'Cuentas recurrentes'),
    'Tạo & Chỉnh sửa sổ tích lũy': ('Create & Edit DCA', '新建与编辑定投', '積立の作成・編集', '적금 생성 및 수정', 'Créer & Modifier DCA', 'Crear y editar DCA'),
    'Chi tiết & Lịch gửi góp': ('Details & Schedule', '详情与缴款计划', '詳細・積立明細', '상세 및 납입 일정', 'Détails & Calendrier', 'Detalles y cronograma'),
    'Tạo sổ tích lũy mới': ('Create recurring book', '新建零存整取存单', '新規積立口座を作成', '새 정기적금 만들기', 'Créer une épargne programmée', 'Crear ahorro recurrente'),
    'Chỉnh sửa sổ tích lũy': ('Edit recurring book', '编辑零存整取存单', '積立口座を編集', '정기적금 수정', 'Modifier une épargne programmée', 'Editar ahorro recurrente'),
    'Tên sổ tích lũy': ('Recurring book name', '定投存单名称', '積立口座名', '적금 통장 이름', 'Nom du livret programmé', 'Nombre de la cuenta'),
    'Số tiền khởi điểm': ('Initial deposit', '初始本金', '初期預入額', '초기 납입금', 'Versement initial', 'Depósito inicial'),
    'Số tiền góp mỗi tháng': ('Monthly contribution', '每月存入金额', '毎月の積立額', '월 납입액', 'Versement mensuel', 'Aporte mensual'),
    'Tổng vốn đã góp': ('Total contributed', '累计投入本金', '積立元本合計', '총 납입 원금', 'Total versé', 'Total aportado'),
    'Tổng tiền nhận dự kiến': ('Expected total payout', '预计到期总额', '満期受取予想額', '예상 만기 수령액', 'Montant total attendu', 'Total esperado'),
    'Số dư tích lũy': ('Recurring balance', '定投余额', '積立預金残高', '정기적금 잔액', 'Solde programmé', 'Saldo recurrente'),
    'Lưu sổ tích lũy': ('Save recurring book', '保存定投存单', '積立口座を保存', '적금 통장 저장', 'Enregistrer le livret', 'Guardar cuenta'),
    'Cập nhật sổ tích lũy': ('Update recurring book', '更新定投存单', '積立口座を更新', '적금 통장 업데이트', 'Mettre à jour', 'Actualizar cuenta'),
    'Xóa sổ tích lũy này': ('Delete this recurring book', '删除该定投存单', 'この積立口座を削除', '이 적금 통장 삭제', 'Supprimer ce livret', 'Eliminar cuenta'),
    'Đã lưu sổ tích lũy vào danh sách!': ('Recurring book saved!', '定投存单已保存！', '積立口座を保存しました！', '적금 통장이 저장되었습니다!', 'Livret programmé enregistré !', '¡Cuenta recurrente guardada!'),
    'Đã cập nhật sổ tích lũy!': ('Recurring book updated!', '定投存单已更新！', '積立口座を更新しました！', '적금 통장이 수정되었습니다!', 'Livret programmé mis à jour !', '¡Cuenta recurrente actualizada!'),
    'Chưa có sổ tích lũy nào được lưu.': ('No recurring books saved yet.', '尚未保存任何定投存单。', '保存された積立口座はまだありません。', '저장된 적금 통장이 없습니다.', 'Aucun livret programmé enregistré.', 'No hay cuentas recurrentes guardadas.'),
    'Số tiền khởi điểm hoặc khoản góp hàng tháng phải lớn hơn 0.': (
        'Initial deposit or monthly contribution must be greater than 0.',
        '初始本金或每月存入金额必须大于 0。',
        '初期預入額または毎月の積立額は0より大きくしてください。',
        '초기 납입금 또는 월 납입액은 0보다 커야 합니다.',
        'Le versement initial ou mensuel doit être supérieur à 0.',
        'El depósito inicial o aporte mensual debe ser mayor que 0.'
    ),
    'Chọn sổ tích lũy để xem chi tiết': ('Select recurring book for details', '选择定投存单查看详情', '詳細を見る積立口座を選択', '상세 보기할 적금 통장 선택', 'Choisir un livret programmé', 'Seleccionar cuenta para detalles'),
    'Biểu đồ Vốn góp vs Tiền lãi tích lũy': ('Contributed Principal vs Accrued Interest', '累计本金与利息增长图', '積立元本 vs 累計利息グラフ', '납입 원금 vs 누적 이자 차트', 'Capital versé vs Intérêts cumulés', 'Capital aportado vs Interés acumulado'),
    'Vốn góp lũy kế': ('Cumulative principal', '累计本金', '累計元本', '누적 원금', 'Capital cumulé', 'Capital acumulado'),
    'Lãi lũy kế': ('Cumulative interest', '累计利息', '累計利息', '누적 이자', 'Intérêts cumulés', 'Interés acumulado'),
    'Lịch gửi góp chi tiết': ('Detailed contribution schedule', '每月缴款与计息明细', '月別積立明細', '월별 적립 상세 내역', 'Calendrier des versements', 'Cronograma de aportes'),

    # Lạm phát & Lãi suất thực
    'Lạm phát & Lãi suất thực': ('Inflation & Real Return', '通胀与实际利率', 'インフレ・実質利回り', '물가상승률 및 실질 금리', 'Inflation & Taux réel', 'Inflación y tasa real'),
    'Có kỳ hạn vs Không kỳ hạn': ('Term vs Demand', '定期 vs 活期', '定期 vs 普通', '정기 vs 자유입출금', 'Terme vs Vue', 'Plazo fijo vs Vista'),
    'Lãi đơn vs Lãi kép': ('Simple vs Compound', '单利 vs 复利', '単利 vs 複利', '단리 vs 복리', 'Simples vs Composés', 'Simple vs Compuesto'),
    'Bậc thang kỳ hạn (CD Ladder)': ('CD Ladder Strategy', '阶梯存款策略 (CD Ladder)', 'ラダー戦略 (CD Ladder)', '예금 사다리 전략 (CD Ladder)', 'Stratégie en escalier (CD Ladder)', 'Escalera de depósitos (CD Ladder)'),
    'Lãi suất danh nghĩa (%/năm)': ('Nominal rate (%/year)', '名义年利率 (%)', '名目年利率 (%)', '명목 연 이율 (%)', 'Taux nominal (%/an)', 'Tasa nominal (%/año)'),
    'Tỷ lệ lạm phát dự kiến (%/năm)': ('Expected inflation (%/year)', '预期年通胀率 (%)', '予想インフレ率 (%/年)', '예상 물가상승률 (%/년)', 'Inflation prévue (%/an)', 'Inflación esperada (%/año)'),
    'Lãi suất thực (Fisher)': ('Real interest rate (Fisher)', '实际利率 (费雪公式)', '実質金利 (フィッシャー式)', '실질 금리 (피셔 방정식)', 'Taux réel (Fisher)', 'Tasa real (Fisher)'),
    'Giá trị danh nghĩa': ('Nominal value', '名义终值', '名目価値', '명목 가치', 'Valeur nominale', 'Valor nominal'),
    'Sức mua thực tế (quy đổi hiện tại)': ('Real purchasing power (today’s money)', '实际购买力（折合现值）', '実質購買力（現在価値換算）', '실질 구매력 (현재 가치 환산)', 'Pouvoir d’achat réel (actuel)', 'Poder adquisitivo real (hoy)'),
    'Sức mua quy đổi hiện tại': ('Real purchasing power', '实际购买力', '実質購買力', '실질 구매력', 'Pouvoir d’achat réel', 'Poder adquisitivo real'),
    'Giá trị bị lạm phát bào mòn': ('Value eroded by inflation', '通胀侵蚀价值', 'インフレによる目減り額', '인플레이션 손실 가치', 'Érosion par l’inflation', 'Erosión por inflación'),
    'Lãi thực nhận sau lạm phát': ('Net real gain after inflation', '扣除通胀后实际收益', 'インフレ調整後実質利益', '물가 반영 실질 수익', 'Gain réel net', 'Ganancia real neta'),
    'Lãi suất thực dương': ('Positive real rate', '实际利率为正', '実質金利プラス', '실질 금리 플러스', 'Taux réel positif', 'Tasa real positiva'),
    'Lãi suất thực âm': ('Negative real rate', '实际利率为负', '実質金利マイナス', '실질 금리 마이너스', 'Taux réel négatif', 'Tasa real negativa'),
    'Cảnh báo lãi suất thực âm': (
        'Your nominal rate is lower than inflation: your balance grows on paper, but real purchasing power declines over time.',
        '名义利率低于通胀率：账面余额虽然增加，但实际购买力正随时间缩水。',
        '名目金利がインフレ率を下回っています。額面は増えても実質購買力は低下します。',
        '명목 금리가 물가상승률보다 낮아 명목 금액은 늘어나도 실질 구매력은 줄어듭니다.',
        'Le taux nominal est inférieur à l’inflation : le pouvoir d’achat réel diminue avec le temps.',
        'La tasa nominal es inferior a la inflación: el poder adquisitivo real disminuye con el tiempo.'
    ),
    'Giải thích lãi suất thực dương': (
        'Your nominal rate outpaces inflation, helping preserve and grow real purchasing power.',
        '名义利率高于通胀率，有助于保值并提升实际购买力。',
        '名目金利がインフレ率を上回っており、実質購買力を維持・拡大できます。',
        '명목 금리가 물가상승률을 상회하여 실질 구매력을 방어하고 늘릴 수 있습니다.',
        'Le taux nominal dépasse l’inflation, préservant et augmentant votre pouvoir d’achat réel.',
        'La tasa nominal supera la inflación, preservando y aumentando tu poder adquisitivo real.'
    ),
    'Biểu đồ Giá trị danh nghĩa vs Sức mua thực tế': (
        'Nominal Value vs Real Purchasing Power',
        '名义终值 vs 实际购买力趋势图',
        '名目価値 vs 実質購買力の推移',
        '명목 가치 vs 실질 구매력 추이',
        'Valeur nominale vs Pouvoir d’achat réel',
        'Valor nominal vs Poder adquisitivo real'
    ),
    'ước tính theo lạm phát': ('estimated at inflation', '按通胀率估算', '想定インフレ率換算', '예상 물가상승률 기준', 'estimé avec inflation', 'estimado con inflación'),

    # Chiến lược bậc thang kỳ hạn (CD Ladder)
    'Giải thích bậc thang kỳ hạn': (
        'Split your capital across multiple staggered terms to balance higher long-term rates with regular liquidity as each rung matures.',
        '将资金分散到多个不同期限的存单中，既享受长期较高利率，又定期获得到期流动性。',
        '資金を複数の満期に分散することで、長期の高金利と定期的な流動性の両立を図ります。',
        '자금을 여러 만기로 분산 예치하여 장기 고금리와 정기적인 유동성을 동시에 확보하는 전략입니다.',
        'Répartissez votre capital sur plusieurs échéances pour combiner taux longs élevés et liquidité régulière.',
        'Divide tu capital en varios plazos escalonados para combinar mejores tasas largas con liquidez periódica.'
    ),
    'Tổng vốn phân bổ': ('Total capital to allocate', '拟分配总资金', '配分総資金', '배분할 총 자금', 'Capital total à répartir', 'Capital total a distribuir'),
    'Chọn các kỳ hạn trong bậc thang (tối thiểu 2)': (
        'Select ladder terms (minimum 2)',
        '选择阶梯期限（至少2项）',
        'ラダーの期間を選択（2つ以上）',
        '사다리 만기 기간 선택 (최소 2개)',
        'Choisir les durées de l’escalier (min. 2)',
        'Seleccionar plazos de la escalera (mín. 2)'
    ),
    'Vui lòng chọn ít nhất 2 kỳ hạn để tạo bậc thang.': (
        'Please select at least 2 terms to build a ladder.',
        '请至少选择 2 个期限以构建阶梯策略。',
        'ラダーを作成するには2つ以上の期間を選択してください。',
        '사다리 전략을 구성하려면 최소 2개 기간을 선택하세요.',
        'Veuillez sélectionner au moins 2 durées.',
        'Selecciona al menos 2 plazos para crear la escalera.'
    ),
    'Lãi suất TB gia quyền': ('Weighted avg. rate', '加权平均利率', '加重平均金利', '가중 평균 금리', 'Taux moyen pondéré', 'Tasa media ponderada'),
    'Số bậc kỳ hạn': ('Number of rungs', '阶梯数量', '分割本数', '사다리 단계 수', 'Nombre de paliers', 'Número de escalones'),
    'Chênh lệch lãi suất so với kỳ hạn ngắn nhất': ('Rate boost vs shortest term', '较最短期限利率提升', '最短期間比の金利上乗せ', '최단 만기 대비 금리 우위', 'Gain de taux vs court terme', 'Mejora vs plazo más corto'),
    'Phân bổ chi tiết từng bậc': ('Detailed ladder allocation', '各阶梯分配明细', '各ステップの配分明細', '단계별 배분 상세', 'Répartition par palier', 'Distribución por escalón'),
    'Bậc': ('Rung', '阶梯', 'ステップ', '단계', 'Palier', 'Escalón'),
    'Tạo toàn bộ sổ bậc thang vào danh mục': (
        'Add all ladder books to portfolio',
        '一键将所有阶梯存单加入列表',
        'すべてのラダー口座をポートフォリオに追加',
        '모든 사다리 통장을 포트폴리오에 추가',
        'Ajouter tous ces livrets au portefeuille',
        'Añadir todos los depósitos a la cartera'
    ),
    'Đã tạo toàn bộ sổ bậc thang vào danh sách sổ có kỳ hạn!': (
        'All ladder books added to your term deposit portfolio!',
        '已将全部阶梯存单添加到定期存单列表！',
        'すべてのラダー口座を定期預金一覧に追加しました！',
        '모든 사다리 통장이 정기예금 목록에 추가되었습니다!',
        'Tous les livrets en escalier ont été ajoutés !',
        '¡Todos los depósitos de la escalera se añadieron a tu cartera!'
    ),
    'Bậc thang': ('Ladder', '阶梯', 'ラダー', '사다리', 'Escalier', 'Escalera'),

    # Mục tiêu nâng cao (Sửa + Nạp thêm nhanh)
    'Tổng quan mục tiêu': ('Goals Overview', '目标总览', '目標一覧', '목표 요약', 'Aperçu des objectifs', 'Resumen de metas'),
    'Thêm & Chỉnh sửa mục tiêu': ('Add & Edit Goal', '新增与编辑目标', '目標の追加・編集', '목표 추가 및 수정', 'Ajouter & Modifier', 'Añadir y editar meta'),
    'Kế hoạch chi tiết': ('Detailed Plan', '详细计划', '詳細計画', '상세 계획', 'Plan détaillé', 'Plan detallado'),
    'Nạp thêm nhanh vào mục tiêu': ('Quick top-up to goal', '快速追加目标存款', '目標にクイック入金', '목표에 빠르게 추가 납입', 'Versement rapide vers un objectif', 'Aporte rápido a una meta'),
    'Chọn mục tiêu': ('Select goal', '选择目标', '目標を選択', '목표 선택', 'Choisir l’objectif', 'Seleccionar meta'),
    'Số tiền nạp thêm': ('Top-up amount', '追加金额', '追加入金額', '추가 납입액', 'Montant à ajouter', 'Monto a añadir'),
    '+ Nạp thêm vào mục tiêu': ('+ Top up goal', '+ 追加存入', '+ 目標に追加', '+ 목표에 추가 납입', '+ Ajouter à l’objectif', '+ Añadir a la meta'),
    'Đã nạp thêm vào mục tiêu!': ('Top-up added to goal!', '已成功追加至储蓄目标！', '目標に追加しました！', '목표 금액에 추가되었습니다!', 'Versement ajouté à l’objectif !', '¡Aporte añadido a la meta!'),
    'Chỉnh sửa mục tiêu đang có': ('Edit existing goal', '编辑现有目标', '既存目標を編集', '기존 목표 수정', 'Modifier un objectif', 'Editar meta existente'),
    'Cập nhật mục tiêu': ('Update goal', '更新目标', '目標を更新', '목표 업데이트', 'Mettre à jour l’objectif', 'Actualizar meta'),
    'Đã cập nhật mục tiêu tiết kiệm!': ('Savings goal updated!', '储蓄目标已更新！', '貯蓄目標を更新しました！', '저축 목표가 수정되었습니다!', 'Objectif mis à jour !', '¡Meta actualizada!'),

    # Dashboard Tổng quan
    'Chào mừng trở lại,': ('Welcome back,', '欢迎回来，', 'おかえりなさい、', '다시 오신 것을 환영합니다,', 'Bon retour,', 'Bienvenido de nuevo,'),
    'Tài khoản mô phỏng SAVORA': ('SAVORA demo account', 'SAVORA 模拟账户', 'SAVORA デモ口座', 'SAVORA 모의 계좌', 'Compte démo SAVORA', 'Cuenta demo SAVORA'),
    'Hiện số dư': ('Show balance', '显示余额', '残高を表示', '잔액 표시', 'Afficher le solde', 'Mostrar saldo'),
    'Số dư thực tế còn trong sổ': ('Actual balance in accounts', '账户内实际余额', '口座内実残高', '계좌 내 실제 잔액', 'Solde réel en compte', 'Saldo real en cuentas'),
    'Lãi đã nhận định kỳ': ('Periodic interest paid out', '已领取的定期利息', '受取済の定期利息', '정기 수령 완료 이자', 'Intérêts déjà versés', 'Interés periódico cobrado'),
    'Tổng giá trị tích lũy': ('Total accumulated value', '累计总价值', '累計総資産額', '총 누적 자산', 'Valeur totale cumulée', 'Valor total acumulado'),
    'Tổng số tiền tiết kiệm': ('Total savings', '储蓄总金额', '総貯蓄額', '총 저축액', 'Épargne totale', 'Ahorro total'),
    'Tổng tiền gốc': ('Total principal', '本金总额', '元本合計', '총 원금', 'Capital total', 'Capital total'),
    'Tổng tiền lãi': ('Total interest', '利息总额', '利息合計', '총 이자', 'Intérêts totaux', 'Interés total'),
    'Sổ tiết kiệm mô phỏng': ('Simulated savings books', '模拟存单数量', '模擬定期口座数', '모의 예금 통장 수', 'Livrets simulés', 'Depósitos simulados'),
    'Tổng số giao dịch': ('Total transactions', '交易总数', '総取引件数', '총 거래 수', 'Total transactions', 'Total transacciones'),
    'Tiến độ mục tiêu tiết kiệm': ('Savings goals progress', '储蓄目标进度', '貯蓄目標の進捗', '저축 목표 진행률', 'Progrès des objectifs', 'Progreso de metas'),
    'Chức năng ưa thích': ('Quick actions', '常用功能', 'クイック機能', '자주 쓰는 기능', 'Accès rapide', 'Accesos rápidos'),
    'Tổng quan tài chính': ('Financial overview', '财务概览', '資産概要', '재무 요약', 'Aperçu financier', 'Resumen financiero'),
    'Biểu đồ phân tích tài sản': ('Asset analytics', '资产分析图表', '資産分析チャート', '자산 분석 차트', 'Analyse des actifs', 'Análisis de activos'),
    'Biểu đồ biến động số dư': ('Balance trend chart', '余额变动趋势图', '残高推移グラフ', '잔액 변동 차트', 'Évolution du solde', 'Tendencia de saldo'),
    'Biểu đồ cơ cấu tiền tiết kiệm': ('Savings structure chart', '储蓄结构图', '貯蓄構成グラフ', '저축 구성 차트', 'Structure de l’épargne', 'Estructura del ahorro'),
    'Cảnh báo đáo hạn': ('Maturity alert', '到期提醒', '満期アラート', '만기 알림', 'Alerte d’échéance', 'Alerta de vencimiento'),
    'Có sổ tiết kiệm sắp đáo hạn trong 30 ngày tới': ('Savings book(s) maturing within 30 days', '有存单将在未来30天内到期', '30日以内に満期を迎える口座があります', '30일 이내 만기 예정 예금이 있습니다', 'Livret(s) arrivant à échéance sous 30 jours', 'Depósito(s) por vencer en 30 días'),
    'Xem lịch đáo hạn': ('View maturity schedule', '查看到期日历', '満期予定を見る', '만기 일정 보기', 'Voir l’échéancier', 'Ver vencimientos'),
    'Hãy mô phỏng hoặc nạp dữ liệu mẫu để xem biểu đồ phân tích tài sản tại đây.': (
        'Simulate a deposit or load sample data to view asset analytics charts here.',
        '请模拟存款或加载示例数据，以在此查看资产分析图表。',
        '預金をシミュレーションするかサンプルデータを読み込むと分析グラフが表示されます。',
        '예금을 시뮬레이션하거나 샘플 데이터를 불러오면 여기에 분석 차트가 표시됩니다.',
        'Simulez un dépôt ou chargez des exemples pour afficher les graphiques.',
        'Simula un depósito o carga datos de muestra para ver los gráficos aquí.'
    ),
    'Lịch sử giao dịch gần đây': ('Recent transactions', '近期交易记录', '最近の取引履歴', '최근 거래 내역', 'Transactions récentes', 'Transacciones recientes'),
    'Bạn chưa có giao dịch nào.': ('You have no transactions yet.', '您暂无任何交易记录。', '取引履歴はまだありません。', '아직 거래 내역이 없습니다.', 'Vous n’avez aucune transaction.', 'Aún no tienes transacciones.'),
    '+ Tạo giao dịch mới': ('+ Create new transaction', '+ 新建交易', '+ 新規取引を作成', '+ 새 거래 추가', '+ Nouvelle transaction', '+ Crear transacción'),
    'Hạng mục': ('Category', '类别', '項目', '항목', 'Catégorie', 'Categoría'),
    'Mốc thời gian': ('Date', '时间点', '日付', '날짜', 'Date', 'Fecha'),
    'Số dư còn trong sổ': ('Balance in book', '存单内余额', '口座内残高', '통장 내 잔액', 'Solde en compte', 'Saldo en cuenta'),
    'Số dư không kỳ hạn': ('Demand balance', '活期余额', '普通預金残高', '자유입출금 잔액', 'Solde à vue', 'Saldo a la vista'),
    'Số dư có kỳ hạn': ('Term balance', '定期余额', '定期預金残高', '정기예금 잔액', 'Solde à terme', 'Saldo a plazo'),
    'Còn lại': ('Remaining', '剩余', '残り', '남은 기간', 'Restant', 'Restante'),

    # Tiết kiệm có kỳ hạn & Quản lý nhiều sổ
    'Lãi suất mẫu chỉ phục vụ mô phỏng, không cập nhật từ ngân hàng.': ('Sample rates are for simulation only and are not updated from any bank.', '参考利率仅用于模拟，不与银行实时同步。', '参考金利はシミュレーション用で、銀行と連動していません。', '샘플 금리는 시뮬레이션 전용이며 은행과 연동되지 않습니다.', 'Taux indicatifs pour simulation uniquement.', 'Tasas de muestra solo para simulación.'),
    'Tạo sổ tiết kiệm mới': ('Create new savings book', '新建定期存单', '新規定期口座を作成', '새 정기예금 통장 만들기', 'Créer un livret à terme', 'Crear nuevo depósito'),
    'Tên sổ tiết kiệm': ('Savings book name', '存单名称', '口座名', '통장 이름', 'Nom du livret', 'Nombre del depósito'),
    'Ví dụ: Sổ tiết kiệm 12 tháng': ('e.g. 12-Month Savings', '例如：12个月定期存单', '例：12か月定期預金', '예: 12개월 정기예금', 'Ex. : Livret 12 mois', 'Ej.: Depósito 12 meses'),
    'Vui lòng nhập tên sổ tiết kiệm.': ('Please enter a savings book name.', '请输入存单名称。', '口座名を入力してください。', '통장 이름을 입력하세요.', 'Veuillez saisir un nom de livret.', 'Por favor ingresa un nombre.'),
    'Số tiền muốn gửi': ('Initial deposit', '初始存款金额', '初期預入金額', '초기 예치 금액', 'Montant initial', 'Monto inicial'),
    'Ngày gửi tiền': ('Start date', '起息日', '開始日', '시작일', 'Date de début', 'Fecha de inicio'),
    'Kỳ hạn gửi': ('Term', '存款期限', '預入期間', '예치 기간', 'Durée', 'Plazo'),
    'Lãi suất năm (%)': ('Annual interest rate (%)', '年利率 (%)', '年利率 (%)', '연 이율 (%)', 'Taux annuel (%)', 'Tasa anual (%)'),
    'Hình thức nhận lãi': ('Interest payment method', '付息方式', '利払方法', '이자 수령 방식', 'Versement des intérêts', 'Método de pago de intereses'),
    'Nhận lãi cuối kỳ': ('At maturity', '到期一次付息', '満期一括受取', '만기 일시 수령', 'À l’échéance', 'Al vencimiento'),
    'Nhận lãi hàng tháng': ('Monthly payout', '按月付息', '毎月受取', '매월 수령', 'Versement mensuel', 'Pago mensual'),
    'Tái tục cả gốc và lãi': ('Reinvest principal and interest', '本息自动转存', '元利自動継続', '원리금 재투자', 'Réinvestir capital et intérêts', 'Reinvertir capital e intereses'),
    'Tần suất tái đầu tư': ('Compounding frequency', '复利周期', '複利周期', '재투자 주기', 'Fréquence de capitalisation', 'Frecuencia de reinversión'),
    'Hàng tháng': ('Monthly', '每月', '毎月', '매월', 'Mensuelle', 'Mensual'),
    'Hàng quý': ('Quarterly', '每季度', '四半期ごと', '분기별', 'Trimestrielle', 'Trimestral'),
    '6 tháng một lần': ('Every 6 months', '每6个月', '半年ごと', '6개월마다', 'Semestrielle', 'Semestral'),
    'Hàng năm': ('Yearly', '每年', '毎年', '매년', 'Annuelle', 'Anual'),
    'Tính toán & Xem trước': ('Calculate & Preview', '计算并预览', '計算してプレビュー', '계산 및 미리보기', 'Calculer et prévisualiser', 'Calcular y previsualizar'),
    'Lưu vào danh sách sổ': ('Save to portfolio', '保存到存单列表', '口座一覧に保存', '통장 목록에 저장', 'Enregistrer le livret', 'Guardar depósito'),
    'Đã lưu sổ tiết kiệm vào danh sách!': ('Savings book saved to portfolio!', '已将存单保存到列表！', '定期口座を一覧に保存しました！', '정기예금 통장이 저장되었습니다!', 'Livret enregistré avec succès !', '¡Depósito guardado con éxito!'),
    'Bảng lãi suất tham khảo': ('Reference interest rates', '参考利率表', '参考金利一覧', '참고 금리표', 'Barème des taux', 'Tasas de referencia'),
    'Kỳ hạn': ('Term', '期限', '期間', '기간', 'Durée', 'Plazo'),
    'Lãi suất năm': ('Annual rate', '年利率', '年利率', '연 이율', 'Taux annuel', 'Tasa anual'),
    'Số tiền gửi phải lớn hơn 0.': ('The deposit amount must be greater than 0.', '存款金额必须大于 0。', '預入金額は0より大きくしてください。', '예치 금액은 0보다 커야 합니다.', 'Le montant doit être supérieur à 0.', 'El monto debe ser mayor que 0.'),
    'Danh sách sổ tiết kiệm đang quản lý': ('Managed savings books', '管理中的存单列表', '管理中の定期口座一覧', '관리 중인 정기예금 통장', 'Livrets enregistrés', 'Depósitos guardados'),
    'Chưa có sổ tiết kiệm nào được lưu.': ('No savings books saved yet.', '尚未保存任何定期存单。', '保存された定期口座はまだありません。', '저장된 정기예금 통장이 없습니다.', 'Aucun livret enregistré.', 'No hay depósitos guardados.'),
    'Chọn sổ để xem chi tiết hoặc mô phỏng rút trước hạn': ('Select a book for details or early withdrawal simulation', '选择存单查看详情或模拟提前支取', '詳細表示または中途解約シミュレーションする口座を選択', '상세 보기 또는 중도 해지 시뮬레이션할 통장 선택', 'Choisir un livret pour les détails ou retrait anticipé', 'Selecciona un depósito para ver detalles o retiro anticipado'),
    'Xóa sổ đang chọn': ('Delete selected book', '删除所选存单', '選択した口座を削除', '선택한 통장 삭제', 'Supprimer ce livret', 'Eliminar depósito'),
    'So sánh các sổ tiết kiệm đang có': ('Compare saved books', '对比现有存单', '保存済みの口座を比較', '보유 통장 비교', 'Comparer vos livrets', 'Comparar tus depósitos'),
    'Kết quả khoản tiết kiệm': ('Deposit summary', '计算结果', '計算結果', '계산 결과', 'Résumé du dépôt', 'Resumen del depósito'),
    'Tiền gốc': ('Principal', '本金', '元本', '원금', 'Capital', 'Capital'),
    'Nhận khi đáo hạn': ('Paid at maturity', '到期实得', '満期受取額', '만기 수령액', 'Reçu à l’échéance', 'Recibido al vencimiento'),
    'Tổng giá trị nhận': ('Total value received', '总计实得', '総受取額', '총 수령액', 'Total reçu', 'Total recibido'),
    'Ngày đáo hạn': ('Maturity date', '到期日', '満期日', '만기일', 'Date d’échéance', 'Fecha de vencimiento'),
    'Trạng thái': ('Status', '状态', 'ステータス', '상태', 'Statut', 'Estado'),
    'Biểu đồ tăng trưởng tài sản': ('Asset growth chart', '资产增长图', '資産推移グラフ', '자산 성장 차트', 'Graphique de croissance', 'Gráfico de crecimiento'),
    'Giá trị': ('Value', '金额', '金額', '금액', 'Valeur', 'Valor'),
    'Lịch tính lãi chi tiết': ('Detailed interest schedule', '计息明细表', '利息明細', '이자 계산 상세', 'Calendrier des intérêts', 'Detalle de intereses'),
    'Kỳ': ('Period', '期数', '回', '회차', 'Période', 'Período'),
    'Từ ngày': ('From', '起始日', '開始日', '시작일', 'Du', 'Desde'),
    'Đến ngày': ('To', '结束日', '終了日', '종료일', 'Au', 'Hasta'),
    'Số ngày': ('Days', '天数', '日数', '일수', 'Jours', 'Días'),
    'Số dư đầu kỳ': ('Opening balance', '期初余额', '期首残高', '기초 잔액', 'Solde initial', 'Saldo inicial'),
    'Tiền lãi': ('Interest', '利息', '利息', '이자', 'Intérêts', 'Interés'),
    'Lãi đã trả': ('Interest paid', '已付利息', '支払済利息', '지급된 이자', 'Intérêts versés', 'Interés pagado'),
    'Số dư cuối kỳ': ('Closing balance', '期末余额', '期末残高', '기말 잔액', 'Solde final', 'Saldo final'),

    # Rút trước hạn
    'Mô phỏng rút tiền trước hạn': ('Early withdrawal simulation', '提前支取模拟', '中途解約シミュレーション', '중도 해지 시뮬레이션', 'Simulation retrait anticipé', 'Simulación de retiro anticipado'),
    'Ngày muốn rút tiền': ('Withdrawal date', '支取日期', '解約予定日', '해지 예정일', 'Date de retrait', 'Fecha de retiro'),
    'Lãi suất ban đầu': ('Original rate', '原定利率', '当初金利', '원래 금리', 'Taux initial', 'Tasa original'),
    'Lãi suất rút trước hạn (%/năm)': ('Early withdrawal rate (%/year)', '提前支取利率 (%/年)', '中途解約利率 (%/年)', '중도 해지 금리 (%/년)', 'Taux anticipé (%/an)', 'Tasa anticipada (%/año)'),
    'Số ngày đã gửi': ('Days held', '已存天数', '預入日数', '예치 일수', 'Jours écoulés', 'Días transcurridos'),
    'Lãi rút trước hạn': ('Early withdrawal interest', '提前支取利息', '中途解約利息', '중도 해지 이자', 'Intérêts anticipés', 'Interés anticipado'),
    'Lãi bị giảm so với lãi gốc': ('Interest lost vs original rate', '较原利率损失利息', '当初金利比の減少額', '원래 금리 대비 손실 이자', 'Manque à gagner', 'Interés perdido'),
    'Tổng tiền nhận lại': ('Total payout on withdrawal', '实得总额', '解約時受取総額', '중도 해지 수령 총액', 'Montant total perçu', 'Total a recibir'),
    'Giải thích rút trước hạn': (
        'Withdrawing early recalculates interest for the actual days held at the lower early-withdrawal rate instead of the contracted term rate.',
        '提前支取将按实际存期以较低的提前支取利率重新计息，而非原定定期利率。',
        '中途解約すると、当初の定期金利ではなく、実際の預入日数に対して低い中途解約利率が適用されます。',
        '중도 해지 시 약정 금리가 아닌 낮은 중도 해지 금리가 실제 예치 일수에 적용되어 이자가 크게 줄어듭니다.',
        'Un retrait anticipé applique un taux réduit sur les jours réellement écoulés au lieu du taux contractuel.',
        'El retiro anticipado recalcula los intereses por los días transcurridos a una tasa menor en lugar de la pactada.'
    ),
    'Lưu ý nhận lãi hàng tháng khi rút sớm': (
        'Note: For monthly interest payouts, banks typically deduct previously paid interest exceeding the early-withdrawal interest from your principal.',
        '注意：对于按月付息存单，银行通常会在本金中扣除已提前支付但超出提前支取利息的部分。',
        '注意：毎月利払口座の場合、すでに支払われた利息と中途解約利息の差額が元本から控除されることが一般的です。',
        '참고: 매월 이자 수령 상품은 기지급된 이자와 중도해지 이자의 차액을 원금에서 차감 정산하는 것이 일반적입니다.',
        'Note : Pour les versements mensuels, l’excédent d’intérêts déjà versés est généralement déduit du capital.',
        'Nota: En pagos mensuales, el banco suele descontar del capital el exceso de intereses ya pagados.'
    ),

    # Lịch đáo hạn
    'Theo dõi ngày đáo hạn và dòng tiền dự kiến của toàn bộ sổ tiết kiệm.': (
        'Track maturity dates and expected payouts across all your savings books.',
        '跟踪所有存单的到期日期及预计回款金额。',
        'すべての定期・積立預金の満期日と受取予定額を一覧で確認できます。',
        '모든 정기예금 및 적금 통장의 만기일과 예상 수령액을 추적합니다.',
        'Suivez les dates d’échéance et les montants attendus de vos livrets.',
        'Controla las fechas de vencimiento y montos esperados de tus depósitos.'
    ),
    'Lọc theo trạng thái': ('Filter by status', '按状态筛选', 'ステータスで絞り込み', '상태별 필터', 'Filtrer par statut', 'Filtrar por estado'),
    'Số ngày còn lại': ('Days remaining', '剩余天数', '残日数', '남은 일수', 'Jours restants', 'Días restantes'),
    'Dòng tiền đáo hạn theo tháng': ('Expected maturity payouts by month', '按月统计到期回款', '月別の満期受取予定額', '월별 만기 수령 예정액', 'Flux d’échéances par mois', 'Pagos por vencimiento mensual'),
    'Tháng đáo hạn': ('Maturity month', '到期月份', '満期月', '만기 월', 'Mois d’échéance', 'Mes de vencimiento'),
    'Không có sổ nào phù hợp bộ lọc.': ('No books match the selected filter.', '没有符合筛选条件的存单。', '条件に一致する口座はありません。', '선택한 필터에 맞는 통장이 없습니다.', 'Aucun livret ne correspond au filtre.', 'Ningún depósito coincide con el filtro.'),
    'Loại sản phẩm': ('Product type', '产品类型', '商品種別', '상품 유형', 'Type de produit', 'Tipo de producto'),

    # Tiết kiệm không kỳ hạn & Giao dịch
    'Lãi tính theo số dư mỗi ngày (365 ngày/năm), cộng vào cuối tháng.': ('Interest accrues daily (365-day year) and is added at month end.', '按日余额计息（365天/年），月末结息。', '日次残高で計算（年365日）、月末に元本へ組入。', '일별 잔액 기준 계산(연 365일), 월말 원금 합산.', 'Intérêts calculés chaque jour (365 j/an), versés fin de mois.', 'Interés diario (365 días/año), sumado a fin de mes.'),
    'Số tiền ban đầu': ('Initial balance', '初始金额', '初期金額', '초기 금액', 'Montant initial', 'Monto inicial'),
    'Ngày bắt đầu': ('Start date', '开始日期', '開始日', '시작일', 'Date de début', 'Fecha de inicio'),
    'Thời gian mô phỏng (tháng)': ('Simulation length (months)', '模拟时长（月）', 'シミュレーション期間（月）', '시뮬레이션 기간 (개월)', 'Durée (mois)', 'Duración (meses)'),
    'Quản lý giao dịch': ('Transaction management', '交易管理', '取引管理', '거래 관리', 'Gestion des transactions', 'Gestión de transacciones'),
    'Ngày giao dịch': ('Transaction date', '交易日期', '取引日', '거래일', 'Date de transaction', 'Fecha de transacción'),
    'Loại giao dịch': ('Transaction type', '交易类型', '取引種別', '거래 유형', 'Type de transaction', 'Tipo de transacción'),
    'Số tiền': ('Amount', '金额', '金額', '금액', 'Montant', 'Monto'),
    'Số tiền giao dịch': ('Transaction amount', '交易金额', '取引金額', '거래 금액', 'Montant de transaction', 'Monto de transacción'),
    'Số dư sau giao dịch': ('Balance after', '交易后余额', '取引後残高', '거래 후 잔액', 'Solde après', 'Saldo posterior'),
    'Gửi tiền': ('Deposit', '存入', '入金', '입금', 'Dépôt', 'Depósito'),
    'Rút tiền': ('Withdraw', '取出', '出金', '출금', 'Retrait', 'Retiro'),
    'Thêm giao dịch': ('Add transaction', '添加交易', '取引を追加', '거래 추가', 'Ajouter une transaction', 'Añadir transacción'),
    'Chỉnh sửa hoặc xóa từng giao dịch': ('Edit or delete individual transaction', '编辑或删除单笔交易', '個別の取引を編集・削除', '개별 거래 수정 또는 삭제', 'Modifier ou supprimer une transaction', 'Editar o eliminar transacción'),
    'Chọn giao dịch': ('Select transaction', '选择交易', '取引を選択', '거래 선택', 'Choisir la transaction', 'Seleccionar transacción'),
    'Lưu thay đổi': ('Save changes', '保存修改', '変更を保存', '변경 저장', 'Enregistrer', 'Guardar cambios'),
    'Xóa giao dịch này': ('Delete this transaction', '删除该交易', 'この取引を削除', '이 거래 삭제', 'Supprimer cette transaction', 'Eliminar transacción'),
    'Đã cập nhật giao dịch.': ('Transaction updated.', '交易已更新。', '取引を更新しました。', '거래가 수정되었습니다.', 'Transaction mise à jour.', 'Transacción actualizada.'),
    'Ngày giao dịch nằm ngoài thời gian mô phỏng.': ('The transaction date is outside the simulation period.', '交易日期超出模拟时间范围。', '取引日がシミュレーション期間外です。', '거래일이 시뮬레이션 기간을 벗어났습니다.', 'Date hors période de simulation.', 'Fecha fuera del período de simulación.'),
    'Số tiền giao dịch phải lớn hơn 0.': ('The transaction amount must be greater than 0.', '交易金额必须大于 0。', '取引金額は0より大きくしてください。', '거래 금액은 0보다 커야 합니다.', 'Le montant doit être supérieur à 0.', 'El monto debe ser mayor que 0.'),
    'Đã thêm:': ('Added:', '已添加：', '追加しました：', '추가됨:', 'Ajouté :', 'Añadido:'),
    'Số tiền rút vượt quá số dư vào ngày': ('Withdrawal exceeds the balance on', '取款金额超过当日余额：', '出金額が残高を超えています：', '출금액이 잔액을 초과했습니다:', 'Retrait supérieur au solde le', 'El retiro supera el saldo el'),
    'Ngày': ('Date', '日期', '日付', '날짜', 'Date', 'Fecha'),
    'Xóa toàn bộ giao dịch': ('Delete all transactions', '清空所有交易', 'すべての取引を削除', '모든 거래 삭제', 'Tout supprimer', 'Eliminar todas'),
    'Điều chỉnh lãi suất': ('Rate changes', '利率调整', '金利変更', '금리 변경', 'Changements de taux', 'Cambios de tasa'),
    'Ngày bắt đầu áp dụng': ('Effective from', '生效日期', '適用開始日', '적용 시작일', 'Date d’effet', 'Fecha de vigencia'),
    'Lãi suất mới (%/năm)': ('New rate (%/year)', '新利率 (%/年)', '新利率 (%/年)', '새 금리 (%/년)', 'Nouveau taux (%/an)', 'Nueva tasa (%/año)'),
    'Thêm thay đổi lãi suất': ('Add rate change', '添加利率变更', '金利変更を追加', '금리 변경 추가', 'Ajouter un changement', 'Añadir cambio de tasa'),
    'Ngày áp dụng nằm ngoài thời gian mô phỏng.': ('The effective date is outside the simulation period.', '生效日期超出模拟时间范围。', '適用日がシミュレーション期間外です。', '적용일이 시뮬레이션 기간을 벗어났습니다.', 'Date d’effet hors simulation.', 'Fecha fuera del período.'),
    'Đã thêm thay đổi lãi suất.': ('Rate change added.', '已添加利率变更。', '金利変更を追加しました。', '금리 변경이 추가되었습니다.', 'Changement de taux ajouté.', 'Cambio de tasa añadido.'),
    'Ngày hiệu lực': ('Effective date', '生效日期', '適用日', '적용일', 'Date d’effet', 'Fecha de vigencia'),
    'Lãi suất mới': ('New rate', '新利率', '新利率', '새 금리', 'Nouveau taux', 'Nueva tasa'),
    'Xóa toàn bộ thay đổi lãi suất': ('Delete all rate changes', '清空利率变更', '金利変更をすべて削除', '모든 금리 변경 삭제', 'Supprimer les changements', 'Eliminar cambios de tasa'),
    'Tính toán tiền gửi không kỳ hạn': ('Calculate demand deposit', '计算活期存款', '普通預金を計算', '자유입출금 계산하기', 'Calculer le dépôt à vue', 'Calcular depósito a la vista'),
    'Kết quả tiết kiệm': ('Results', '储蓄结果', '計算結果', '계산 결과', 'Résultats', 'Resultados'),
    'Vốn gốc ròng': ('Net principal', '净本金', '純元本', '순 원금', 'Capital net', 'Capital neto'),
    'Số dư': ('Balance', '余额', '残高', '잔액', 'Solde', 'Saldo'),
    'Bảng tổng hợp lãi theo tháng': ('Monthly summary', '按月汇总表', '月別サマリー', '월별 요약표', 'Résumé mensuel', 'Resumen mensual'),
    'Xem chi tiết từng ngày': ('Show daily details', '查看每日明细', '日別明細を見る', '일별 상세 보기', 'Détails quotidiens', 'Ver detalles diarios'),
    'Tháng': ('Month', '月份', '月', '월', 'Mois', 'Mes'),
    'Tiền gửi': ('Deposits', '存入金额', '入金額', '입금액', 'Dépôts', 'Depósitos'),
    'Tiền rút': ('Withdrawals', '取出金额', '出金額', '출금액', 'Retraits', 'Retiros'),
    'Lãi phát sinh': ('Interest accrued', '产生利息', '発生利息', '발생 이자', 'Intérêts courus', 'Interés devengado'),
    'Lãi đã cộng': ('Interest added', '已结利息', '組入利息', '합산 이자', 'Intérêts capitalisés', 'Interés sumado'),
    'Số dư cuối tháng': ('Month-end balance', '月末余额', '月末残高', '월말 잔액', 'Solde fin de mois', 'Saldo fin de mes'),
    'Số dư đầu ngày': ('Opening balance', '日初余额', '期首残高', '일초 잔액', 'Solde d’ouverture', 'Saldo inicial'),
    'Lãi trong ngày': ('Daily interest', '当日利息', '日次利息', '일일 이자', 'Intérêt du jour', 'Interés diario'),
    'Lãi được cộng': ('Interest added', '入账利息', '加算利息', '가산 이자', 'Intérêt ajouté', 'Interés añadido'),
    'Số dư cuối ngày': ('Closing balance', '日终余额', '期末残高', '일말 잔액', 'Solde de clôture', 'Saldo final'),

    # So sánh tiết kiệm
    'Số tiền đầu tư': ('Investment amount', '投资金额', '投資金額', '투자 금액', 'Montant investi', 'Monto a invertir'),
    'Thời gian gửi': ('Duration', '存款时长', '預入期間', '예치 기간', 'Durée', 'Duración'),
    'Lãi suất có kỳ hạn (%/năm)': ('Term rate (%/year)', '定期利率 (%/年)', '定期金利 (%/年)', '정기예금 금리 (%/년)', 'Taux à terme (%/an)', 'Tasa plazo fijo (%/año)'),
    'Lãi suất không kỳ hạn (%/năm)': ('Demand rate (%/year)', '活期利率 (%/年)', '普通金利 (%/年)', '자유입출금 금리 (%/년)', 'Taux à vue (%/an)', 'Tasa a la vista (%/año)'),
    'So sánh hai sản phẩm': ('Compare the two products', '对比两款产品', '2つの商品を比較', '두 상품 비교하기', 'Comparer les produits', 'Comparar ambos productos'),
    'Sản phẩm': ('Product', '产品', '商品', '상품', 'Produit', 'Producto'),
    'Tổng giá trị': ('Total value', '总价值', '合計額', '총액', 'Valeur totale', 'Valor total'),
    'Gửi có kỳ hạn cao hơn': ('Term deposit earns more by', '定期存款收益更高：', '定期預金が上回る差額：', '정기예금이 더 높음:', 'Le dépôt à terme rapporte plus de', 'El plazo fijo gana más por'),
    'Gửi không kỳ hạn cao hơn': ('Demand deposit earns more by', '活期存款收益更高：', '普通預金が上回る差額：', '자유입출금이 더 높음:', 'Le dépôt à vue rapporte plus de', 'A la vista gana más por'),
    'Hai phương án có giá trị tương đương.': ('Both options have the same value.', '两种方案最终价值相同。', '両方の選択肢は同額です。', '두 옵션의 최종 가치가 동일합니다.', 'Les deux options sont équivalentes.', 'Ambas opciones tienen el mismo valor.'),
    'Biểu đồ so sánh tổng giá trị nhận được': ('Total value comparison', '总收益对比图', '総受取額の比較', '총 수령액 비교 차트', 'Comparaison de la valeur totale', 'Comparación de valor total'),
    'So sánh lãi đơn và lãi kép': ('Simple vs compound interest', '单利与复利对比', '単利と複利の比較', '단리 vs 복리 비교', 'Intérêts simples vs composés', 'Interés simple vs compuesto'),
    'Số tiền gốc': ('Principal amount', '本金金额', '元本金額', '원금 금액', 'Montant du capital', 'Monto principal'),
    'Thời gian đầu tư (năm)': ('Investment period (years)', '投资年限（年）', '投資期間（年）', '투자 기간 (년)', 'Durée (années)', 'Período (años)'),
    'Tần suất nhập lãi': ('Compounding frequency', '复利频率', '複利頻度', '복리 주기', 'Fréquence de capitalisation', 'Frecuencia de capitalización'),
    'Tiền lãi đơn': ('Simple interest', '单利利息', '単利利息', '단리 이자', 'Intérêts simples', 'Interés simple'),
    'Tiền lãi kép': ('Compound interest', '复利利息', '複利利息', '복리 이자', 'Intérêts composés', 'Interés compuesto'),
    'Chênh lệch': ('Difference', '差额', '差額', '차액', 'Différence', 'Diferencia'),
    'Tăng trưởng Lãi đơn vs Lãi kép theo thời gian': ('Simple vs Compound growth over time', '单利与复利随时间增长趋势', '単利と複利の推移比較', '시간에 따른 단리 vs 복리 성장', 'Évolution intérêts simples vs composés', 'Crecimiento simple vs compuesto'),
    'Lãi đơn': ('Simple interest', '单利', '単利', '단리', 'Intérêts simples', 'Interés simple'),
    'Lãi kép': ('Compound interest', '复利', '複利', '복리', 'Intérêts composés', 'Interés compuesto'),
    'Năm': ('Year', '年', '年', '년', 'Année', 'Año'),

    # Mục tiêu tiết kiệm (Nhiều mục tiêu)
    'Thêm mục tiêu tiết kiệm mới': ('Add new savings goal', '新增储蓄目标', '新しい貯蓄目標を追加', '새 저축 목표 추가', 'Ajouter un objectif', 'Añadir nueva meta'),
    'Tên mục tiêu': ('Goal name', '目标名称', '目標名', '목표 이름', 'Nom de l’objectif', 'Nombre de la meta'),
    'Ví dụ: Quỹ mua xe, Du lịch': ('e.g. Emergency Fund, Travel', '例如：购车基金、旅游', '例：旅行資金、緊急資金', '예: 비상금, 여행 자금', 'Ex. : Voyage, Fonds d’urgence', 'Ej.: Fondo de viaje'),
    'Vui lòng nhập tên mục tiêu.': ('Please enter a goal name.', '请输入目标名称。', '目標名を入力してください。', '목표 이름을 입력하세요.', 'Veuillez saisir un nom d’objectif.', 'Por favor ingresa un nombre.'),
    'Số tiền mục tiêu': ('Target amount', '目标金额', '目標金額', '목표 금액', 'Montant cible', 'Monto objetivo'),
    'Số tiền đang có': ('Current saved', '当前已有金额', '現在の貯蓄額', '현재 보유 금액', 'Montant actuel', 'Monto actual'),
    'Tiết kiệm mỗi tháng': ('Monthly saving', '每月储蓄', '毎月の積立額', '매월 저축액', 'Épargne mensuelle', 'Ahorro mensual'),
    'Lợi suất kỳ vọng (%/năm)': ('Expected return (%/year)', '预期年化收益率 (%)', '想定利回り (%/年)', '예상 수익률 (%/년)', 'Rendement attendu (%/an)', 'Rendimiento esperado (%/año)'),
    'Lưu mục tiêu tiết kiệm': ('Save savings goal', '保存储蓄目标', '貯蓄目標を保存', '저축 목표 저장', 'Enregistrer l’objectif', 'Guardar meta'),
    'Đã thêm mục tiêu tiết kiệm!': ('Savings goal added!', '已添加储蓄目标！', '貯蓄目標を追加しました！', '저축 목표가 추가되었습니다!', 'Objectif ajouté !', '¡Meta de ahorro añadida!'),
    'Mục tiêu phải lớn hơn 0.': ('The target must be greater than 0.', '目标金额必须大于 0。', '目標金額は0より大きくしてください。', '목표 금액은 0보다 커야 합니다.', 'L’objectif doit être supérieur à 0.', 'La meta debe ser mayor que 0.'),
    'Danh sách mục tiêu của bạn': ('Your savings goals', '您的储蓄目标列表', 'あなたの貯蓄目標一覧', '내 저축 목표 목록', 'Vos objectifs d’épargne', 'Tus metas de ahorro'),
    'Chưa có mục tiêu tiết kiệm nào.': ('No savings goals yet.', '暂无任何储蓄目标。', '貯蓄目標はまだありません。', '등록된 저축 목표가 없습니다.', 'Aucun objectif enregistré.', 'No hay metas registradas.'),
    'Số tiền còn thiếu': ('Remaining needed', '仍需储蓄', '不足額', '부족 금액', 'Reste à épargner', 'Falta ahorrar'),
    'Hoàn thành': ('Completed', '完成度', '達成率', '달성률', 'Complété', 'Completado'),
    'Chọn mục tiêu để xem kế hoạch chi tiết': ('Select a goal to view detailed plan', '选择目标查看详细计划', '詳細計画を見る目標を選択', '상세 계획을 볼 목표 선택', 'Choisir un objectif pour le plan détaillé', 'Selecciona una meta para ver el plan'),
    'Xóa mục tiêu này': ('Delete this goal', '删除该目标', 'この目標を削除', '이 목표 삭제', 'Supprimer cet objectif', 'Eliminar meta'),
    'Bạn đã đạt mục tiêu tiết kiệm!': ('You have reached this goal!', '您已达成该储蓄目标！', 'この貯蓄目標を達成しました！', '이 저축 목표를 달성했습니다!', 'Objectif atteint !', '¡Has alcanzado esta meta!'),
    'Chưa thể đạt mục tiêu với kế hoạch này.': ('This plan cannot reach the goal.', '按当前计划无法达成目标。', 'この計画では目標に到達できません。', '현재 계획으로는 목표를 달성할 수 없습니다.', 'Impossible d’atteindre l’objectif ainsi.', 'Este plan no permite alcanzar la meta.'),
    'Dự kiến đạt mục tiêu sau': ('Estimated to reach goal in', '预计达成目标需要', '目標達成までの目安：', '목표 달성 예상 기간:', 'Objectif atteint dans', 'Meta alcanzada en'),
    'Mục tiêu': ('Target', '目标', '目標', '목표', 'Objectif', 'Meta'),
    'Số dư dự kiến': ('Projected balance', '预计余额', '予想残高', '예상 잔액', 'Solde prévu', 'Saldo proyectado'),
    'Thời gian dự kiến': ('Estimated time', '预计时间', '予想期間', '예상 기간', 'Durée estimée', 'Tiempo estimado'),
    'Dự kiến tích lũy': ('Projected savings', '预计累计', '予想積立額', '예상 누적액', 'Épargne prévue', 'Ahorro proyectado'),
    'Kế hoạch từng tháng': ('Monthly plan', '每月计划表', '月別計画', '월별 계획', 'Plan mensuel', 'Plan mensual'),
    'Tiền góp': ('Contribution', '存入额', '積立額', '납입액', 'Versement', 'Aporte'),
    'Tổng số dư': ('Total balance', '总余额', '総残高', '총 잔액', 'Solde total', 'Saldo total'),

    # Ngoại tệ & Báo cáo
    'Dùng tỷ giá mẫu tham khảo hoặc tỷ giá bạn đã sửa ở thanh bên.': ('Uses simulated reference rates or rates edited in the sidebar.', '使用模拟参考汇率或您在侧边栏修改的汇率。', '模擬参考レートまたはサイドバーで編集したレートを使用します。', '모의 참고 환율 또는 사이드바에서 수정한 환율을 사용합니다.', 'Utilise les taux simulés ou modifiés dans le menu.', 'Usa tasas simuladas o editadas en el menú lateral.'),
    'Từ': ('From', '从', '変換元', '변환 전', 'De', 'De'),
    'Sang': ('To', '到', '変換先', '변환 후', 'Vers', 'A'),
    'bằng': ('equals', '等于', '＝', '=', 'égale', 'equivale a'),
    'Tỷ giá quy đổi': ('Conversion rate', '换算汇率', '換算レート', '적용 환율', 'Taux de conversion', 'Tasa de conversión'),
    'Bảng tỷ giá đang dùng': ('Reference rates in use', '当前使用汇率表', '適用中の参考レート一覧', '적용 중인 참고 환율표', 'Taux de référence utilisés', 'Tasas de referencia en uso'),
    'Mã': ('Code', '代码', 'コード', '코드', 'Code', 'Código'),
    'Tên': ('Name', '名称', '名称', '이름', 'Nom', 'Nombre'),
    'VND cho 1 đơn vị': ('VND per 1 unit', '每单位折合 VND', '1単位あたり VND', '1단위당 VND', 'VND par unité', 'VND por 1 unidad'),
    'Tổng hợp theo sản phẩm & sổ tiết kiệm': ('Summary by product & savings book', '按产品与存单汇总', '商品・口座別の集計', '상품 및 통장별 요약', 'Résumé par produit et livret', 'Resumen por producto y depósito'),
    'So sánh các hình thức tiết kiệm': ('Comparison of savings types', '不同储蓄方式对比', '預金タイプ別の比較', '저축 유형별 비교', 'Comparaison des types d’épargne', 'Comparación de tipos de ahorro'),
    'Chưa có kết quả mô phỏng để tạo báo cáo.': ('No simulation data available for reporting yet.', '暂无模拟数据可生成报告。', 'レポート用のシミュレーションデータがまだありません。', '보고서를 생성할 시뮬레이션 데이터가 없습니다.', 'Aucune donnée de simulation à exporter.', 'Sin datos para generar informes.'),
    'Tải báo cáo tổng hợp (CSV)': ('Download summary report (CSV)', '下载汇总报告 (CSV)', '集計レポートをダウンロード (CSV)', '요약 보고서 다운로드 (CSV)', 'Télécharger le rapport (CSV)', 'Descargar informe (CSV)'),
    'Ngày kết thúc': ('End date', '结束日期', '終了日', '종료일', 'Date de fin', 'Fecha de fin'),
    'Lịch sử giao dịch': ('Transaction history', '交易历史', '取引履歴', '거래 내역', 'Historique des transactions', 'Historial de transacciones'),
    'Tải lịch sử giao dịch (CSV)': ('Download transactions (CSV)', '下载交易记录 (CSV)', '取引履歴をダウンロード (CSV)', '거래 내역 다운로드 (CSV)', 'Télécharger les transactions (CSV)', 'Descargar transacciones (CSV)'),
    'Chưa có giao dịch nào.': ('No transactions yet.', '暂无交易记录。', '取引はまだありません。', '거래 내역이 없습니다.', 'Aucune transaction.', 'Sin transacciones.'),
    'Lịch sử thay đổi lãi suất': ('Rate change history', '利率变更历史', '金利変更履歴', '금리 변경 내역', 'Historique des taux', 'Historial de tasas'),
    'Tải lịch sử lãi suất (CSV)': ('Download rate history (CSV)', '下载利率记录 (CSV)', '金利履歴をダウンロード (CSV)', '금리 내역 다운로드 (CSV)', 'Télécharger les taux (CSV)', 'Descargar tasas (CSV)'),
    'Chưa có thay đổi lãi suất.': ('No rate changes yet.', '暂无利率变更记录。', '金利変更はまだありません。', '금리 변경 내역이 없습니다.', 'Aucun changement de taux.', 'Sin cambios de tasa.'),
    'Chưa có dữ liệu.': ('No data yet.', '暂无数据。', 'データがありません。', '데이터가 없습니다.', 'Aucune donnée.', 'Sin datos.'),
    'Ví dụ: 10000, 10.000 hoặc 1.234,50': ('Example: 10000, 10.000 or 1.234,50', '示例：10000、10.000 或 1.234,50', '例：10000、10.000 または 1.234,50', '예: 10000, 10.000 또는 1.234,50', 'Ex. : 10000, 10.000 ou 1.234,50', 'Ej.: 10000, 10.000 o 1.234,50'),
    'Vui lòng nhập số tiền hợp lệ lớn hơn 0 (chỉ dùng chữ số và dấu . hoặc ,).': (
        'Please enter a valid positive number (digits and . or , only).',
        '请输入大于 0 的有效数字（仅含数字及小数点/逗号）。',
        '0より大きい有効な数値を入力してください。',
        '0보다 큰 유효한 숫자를 입력하세요.',
        'Veuillez saisir un montant valide supérieur à 0.',
        'Por favor ingresa un monto válido mayor a 0.'
    ),
    'Tỷ giá': ('Exchange rate', '汇率', '為替レート', '환율', 'Taux de change', 'Tipo de cambio'),
    'Cảnh báo ngoại tệ': (
        'Sample rates simulate VND deposits; in Vietnam, real USD deposits earn 0% per year.',
        '应用内参考利率按越南盾模拟；在越南，实际美元存款年利率为 0%。',
        '参考金利はVND預金のシミュレーションです。ベトナムの実際のUSD預金金利は年0%です。',
        '샘플 금리는 VND 예금 기준이며, 베트남의 실제 USD 예금 금리는 연 0%입니다.',
        'Les taux simulent des dépôts en VND ; au Vietnam, les dépôts USD rapportent 0 %/an.',
        'Las tasas simulan depósitos en VND; en Vietnam, los depósitos en USD rinden 0%/año.'
    ),
    'Chân trang': (
        'SAVORA 5.0 | A personal savings simulator for learning and presentations. SAVORA is not a bank and handles no real money.',
        'SAVORA 5.0 | 仅供学习与演示使用的个人储蓄模拟应用。SAVORA 不是银行，不涉及真实资金交易。',
        'SAVORA 5.0 | 学習・プレゼン用の個人貯蓄シミュレーターです。SAVORAは銀行ではなく実資金は扱いません。',
        'SAVORA 5.0 | 학습 및 발표용 개인 저축 시뮬레이터입니다. SAVORA는 은행이 아니며 실제 자금을 거래하지 않습니다.',
        'SAVORA 5.0 | Simulateur d’épargne éducatif. SAVORA n’est pas une banque et ne gère pas d’argent réel.',
        'SAVORA 5.0 | Simulador de ahorro personal para aprendizaje y presentaciones. No es un banco ni maneja dinero real.'
    ),

    # Tên tiền tệ
    'Việt Nam Đồng': ('Vietnamese Dong', '越南盾', 'ベトナムドン', '베트남 동', 'Dong vietnamien', 'Dong vietnamita'),
    'Đô la Mỹ': ('US Dollar', '美元', '米ドル', '미국 달러', 'Dollar américain', 'Dólar estadounidense'),
    'Bảng Anh': ('British Pound', '英镑', '英ポンド', '영국 파운드', 'Livre sterling', 'Libra esterlina'),
    'Yên Nhật': ('Japanese Yen', '日元', '日本円', '일본 엔', 'Yen japonais', 'Yen japonés'),
    'Nhân dân tệ': ('Chinese Yuan', '人民币', '人民元', '중국 위안', 'Yuan chinois', 'Yuan chino'),
    'Won Hàn Quốc': ('Korean Won', '韩元', '대한민국 원', '대한민국 원', 'Won sud-coréen', 'Won surcoreano'),
    'Đô la Singapore': ('Singapore Dollar', '新加坡元', 'シンガポールドル', '싱가포르 달러', 'Dollar singapourien', 'Dólar de Singapur'),
    'Đô la Úc': ('Australian Dollar', '澳大利亚元', '豪ドル', '호주 달러', 'Dollar australien', 'Dólar australiano'),
    'Euro': ('Euro', '欧元', 'ユーロ', '유로', 'Euro', 'Euro'),
}

BAN_VIET_MO_RONG = {
    "Giả định mục tiêu": (
        "Giả định dự báo: lợi suất kỳ vọng và khoản góp mỗi tháng không đổi; lãi nhập gốc hàng tháng "
        "(lãi suất năm / 12). Chưa mô phỏng biến động lợi suất hoặc khoản góp thay đổi theo thời gian."
    ),
    "Công cụ quy đổi ngoại tệ mô phỏng": (
        "Công cụ quy đổi ngoại tệ mô phỏng: tỷ giá là giá trị tham khảo cài sẵn hoặc do bạn tự sửa, "
        "không phải tỷ giá thị trường thực."
    ),
    "Cảnh báo ngoại tệ": (
        "Lãi suất mẫu trong app là mô phỏng theo VND; thực tế tiền gửi USD tại Việt Nam có lãi suất 0%/năm."
    ),
    "Chân trang": (
        "SAVORA 5.0 | Ứng dụng mô phỏng quản lý tiết kiệm phục vụ học tập và thuyết trình. "
        "SAVORA không phải ngân hàng và không thực hiện giao dịch tiền thật."
    ),
    "Giải thích rút trước hạn": (
        "Khi rút trước hạn, ngân hàng sẽ tính lại toàn bộ tiền lãi theo lãi suất rút trước hạn "
        "(thường tương đương không kỳ hạn) trên số ngày thực gửi thay vì lãi suất kỳ hạn ban đầu."
    ),
    "Lưu ý nhận lãi hàng tháng khi rút sớm": (
        "Lưu ý: Với sổ nhận lãi hàng tháng, nếu tổng tiền lãi đã nhận trước đó cao hơn tiền lãi rút trước hạn, "
        "ngân hàng thường sẽ khấu trừ phần chênh lệch vào tiền gốc khi tất toán."
    ),
    "Cảnh báo lãi suất thực âm": (
        "Lãi suất danh nghĩa thấp hơn lạm phát: số dư trên sổ vẫn tăng nhưng sức mua thực tế bị giảm dần theo thời gian."
    ),
    "Giải thích lãi suất thực dương": (
        "Lãi suất danh nghĩa cao hơn lạm phát, giúp bảo toàn và gia tăng sức mua thực tế theo thời gian."
    ),
    "Giải thích bậc thang kỳ hạn": (
        "Chia nhỏ nguồn vốn sang nhiều kỳ hạn gối đầu nhau để vừa hưởng lãi suất cao của kỳ hạn dài, "
        "vừa có dòng tiền đáo hạn định kỳ đảm bảo tính thanh khoản."
    ),
}


def T(chuoi):
    """Dịch nhãn sang ngôn ngữ đang chọn, tự xử lý hậu tố ' (USD)', 'X tháng', 'X ngày'."""
    nn = st.session_state.get("ngon_ngu", "vi")
    if not isinstance(chuoi, str):
        return chuoi
    if nn == "vi":
        return BAN_VIET_MO_RONG.get(chuoi, chuoi)

    idx = CHI_SO_NN.get(nn, 0)
    if chuoi in DICH:
        return DICH[chuoi][idx]

    goc, dau, duoi = chuoi.rpartition(" (")
    if dau and goc in DICH:
        return DICH[goc][idx] + dau + duoi

    for duoi_dv, khoa_dv in ((" tháng", "tháng"), (" ngày", "ngày")):
        if chuoi.endswith(duoi_dv):
            so = chuoi[:-len(duoi_dv)]
            don_vi = DICH[khoa_dv][idx]
            return f"{so}{don_vi}" if nn in ("zh", "ja", "ko") else f"{so} {don_vi}"

    return chuoi


def dich_bang(du_lieu):
    return [{T(k): T(v) for k, v in d.items()} for d in du_lieu]


# ============================================================
# 4. HÀM ĐỊNH DẠNG, KIỂM TRA ĐẦU VÀO, CHIP CHỌN NHANH & THẺ UI
# ============================================================

def quy_doi(so_vnd):
    return round(so_vnd / TY_GIA, NGOAI_TE[MA_TIEN]["le"])


def viet_so(so, le):
    chuoi = f"{so:,.{le}f}"
    return chuoi.replace(",", "_").replace(".", ",").replace("_", ".")


def dinh_dang_tien(so_vnd):
    tien = NGOAI_TE[MA_TIEN]
    return f"{viet_so(quy_doi(so_vnd), tien['le'])} {tien['ky_hieu']}"


def phan_tich_so(chuoi):
    """Đọc số người dùng nhập (10000 | 10.000 | 10,000 | 1.234,50). Trả None nếu âm/không hợp lệ."""
    if not chuoi or not chuoi.strip():
        return 0.0
    text = chuoi.strip()
    if any(c not in "0123456789., " for c in text):
        return None
    sach = "".join(c for c in text if c.isdigit() or c in ".,")
    if not sach:
        return None
    vi_tri = max(sach.rfind("."), sach.rfind(","))
    phan_le = ""
    if vi_tri >= 0 and len(sach) - vi_tri - 1 in (1, 2):
        sach, phan_le = sach[:vi_tri], sach[vi_tri + 1:]
    phan_nguyen = "".join(c for c in sach if c.isdigit())
    if not phan_nguyen and not phan_le:
        return None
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
    if st.session_state.get("ngon_ngu", "vi") != "vi":
        return ""
    so = quy_doi(so_vnd)
    nguyen = int(so)
    le = int(round((so - nguyen) * 100))
    chu = doc_so_nguyen(nguyen)
    if le:
        chu += " phẩy " + ("không " if le < 10 else "") + doc_so_nguyen(le)
    return (chu + " " + NGOAI_TE[MA_TIEN]["doc"]).capitalize() \
        if MA_TIEN == "VND" else \
        chu[0].upper() + chu[1:] + " " + NGOAI_TE[MA_TIEN]["doc"]


def gia_tri_goi_y(so_vnd):
    if MA_TIEN == "VND":
        return viet_so(so_vnd, 0)
    so = float(f"{(so_vnd / TY_GIA):.2g}")
    return viet_so(so, 0)


def nhan_chip_tien(so_vnd):
    """Nhãn gọn trên nút chọn nhanh mệnh giá theo đơn vị tiền tệ đang chọn."""
    nn = st.session_state.get("ngon_ngu", "vi")
    if MA_TIEN == "VND":
        if so_vnd >= 1_000_000_000:
            so = so_vnd / 1_000_000_000
            dv = "tỷ" if nn == "vi" else "B"
            return f"{so:g} {dv}"
        if so_vnd >= 1_000_000:
            so = so_vnd / 1_000_000
            dv = "tr" if nn == "vi" else "M"
            return f"{so:g}{'' if dv == 'M' else ' '}{dv}"
        return viet_so(so_vnd, 0)
    return f"{gia_tri_goi_y(so_vnd)} {NGOAI_TE[MA_TIEN]['ky_hieu']}"


def gan_gia_tri_o(key, chuoi_moi):
    st.session_state[key] = chuoi_moi


def nhap_tien(nhan, mac_dinh_vnd, khoa, cho_phep_0=False, chinh_xac=False, muc_nhanh=None):
    key = f"{khoa}_{MA_TIEN}"
    if chinh_xac:
        mac_dinh = viet_so(quy_doi(mac_dinh_vnd), NGOAI_TE[MA_TIEN]["le"])
    else:
        mac_dinh = gia_tri_goi_y(mac_dinh_vnd)
    if key not in st.session_state:
        st.session_state[key] = mac_dinh
    gia_tri = st.text_input(
        f"{T(nhan)} ({MA_TIEN})",
        key=key,
        help=T("Ví dụ: 10000, 10.000 hoặc 1.234,50")
    )

    if muc_nhanh:
        cols_chip = st.columns(len(muc_nhanh))
        for idx, (col_c, muc_vnd) in enumerate(zip(cols_chip, muc_nhanh)):
            chuoi_dat = gia_tri_goi_y(muc_vnd)
            col_c.button(
                nhan_chip_tien(muc_vnd),
                key=f"chip_{khoa}_{idx}_{MA_TIEN}",
                on_click=gan_gia_tri_o,
                args=(key, chuoi_dat),
                use_container_width=True
            )

    so_goc = phan_tich_so(gia_tri)
    if so_goc is None or (so_goc <= 0 and not cho_phep_0):
        st.caption(f"{T('Vui lòng nhập số tiền hợp lệ lớn hơn 0 (chỉ dùng chữ số và dấu . hoặc ,).')}")
        return 0.0

    so = round(so_goc, NGOAI_TE[MA_TIEN]["le"])
    so_vnd = so * TY_GIA
    if chinh_xac and gia_tri == mac_dinh:
        so_vnd = mac_dinh_vnd
    if so_vnd > 0:
        them = f" ≈ {viet_so(so_vnd, 0)} ₫" if MA_TIEN != "VND" else ""
        note = f"{tien_bang_chu(so_vnd)}{them}".strip()
        note_html = f'<div class="money-note">{note}</div>' if note else ""
        st.markdown(
            f'<div class="money-box">'
            f'<div class="money-value">{dinh_dang_tien(so_vnd)}</div>'
            f'{note_html}'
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


def badge_trang_thai(trang_thai):
    """Tạo badge màu trực quan cho trạng thái sổ, mục tiêu hoặc lãi suất thực."""
    lop = {
        "Đang hoạt động": "badge-active",
        "Đã đạt mục tiêu": "badge-active",
        "Lãi suất thực dương": "badge-active",
        "Đang tích lũy": "badge-info",
        "Sắp đáo hạn": "badge-soon",
        "Đã đáo hạn": "badge-matured",
        "Lãi suất thực âm": "badge-danger",
    }.get(trang_thai, "badge-matured")
    return (
        f'<span class="status-badge {lop}">'
        f'<span class="badge-dot"></span>{html.escape(T(trang_thai))}</span>'
    )


def ve_the_tong_quan(bieu_tuong, nhan, gia_tri, phu=""):
    phu_html = f'<div class="stat-sub">{phu}</div>' if phu else ""
    return (
        '<div class="stat-card">'
        '<div class="stat-left">'
        f'<div class="stat-icon">{icon(bieu_tuong, 23)}</div>'
        '<div>'
        f'<div class="stat-label">{T(nhan)}</div>'
        f'<div class="stat-value">{gia_tri}</div>'
        f'{phu_html}'
        '</div>'
        '</div>'
        '<svg width="56" height="28" viewBox="0 0 64 32" fill="none">'
        '<path d="M2 26 C14 26, 18 14, 30 18 C42 22, 48 6, 62 8" '
        'stroke="#15803D" stroke-width="2" stroke-linecap="round" opacity="0.5"/>'
        '</svg>'
        '</div>'
    )


def ve_the_so_co_ky_han(s):
    """Thẻ sổ tiết kiệm có kỳ hạn trực quan kèm thanh tiến độ kỳ hạn & badge màu."""
    tt, con_lai = xac_dinh_trang_thai_so(s["ngay_dao_han"])
    tong_ngay = max((s["ngay_dao_han"] - s["ngay_bat_dau"]).days, 1)
    da_qua = max(min((date.today() - s["ngay_bat_dau"]).days, tong_ngay), 0)
    pct = round(da_qua / tong_ngay * 100.0, 1)
    nhan_ky = T(f"{s['so_thang']} tháng")
    nhan_con_lai = T(f"{max(con_lai, 0)} ngày")
    return (
        '<div class="book-card">'
        '<div class="book-top">'
        '<div>'
        f'<div class="book-name">{html.escape(T(s["ten_so"]))}</div>'
        f'<div class="book-meta">{s["lai_suat"]:.2f}% · {nhan_ky} · {html.escape(T(s["cach_tra_lai"]))}</div>'
        '</div>'
        f'{badge_trang_thai(tt)}'
        '</div>'
        '<div class="book-grid">'
        f'<div><div class="book-k">{T("Tiền gốc")}</div><div class="book-v">{dinh_dang_tien(s["tien_goc"])}</div></div>'
        f'<div><div class="book-k">{T("Tiền lãi")}</div><div class="book-v book-v-green">+{dinh_dang_tien(s["tong_lai"])}</div></div>'
        f'<div><div class="book-k">{T("Tổng giá trị nhận")}</div><div class="book-v">{dinh_dang_tien(s["tong_nhan"])}</div></div>'
        '</div>'
        f'<div class="book-prog-bar"><div class="book-prog-fill" style="width:{pct}%"></div></div>'
        '<div class="book-foot">'
        f'<span>{s["ngay_bat_dau"].strftime("%d/%m/%Y")} → {s["ngay_dao_han"].strftime("%d/%m/%Y")}</span>'
        f'<span>{T("Còn lại")}: <b>{nhan_con_lai}</b></span>'
        '</div>'
        '</div>'
    )


def ve_the_so_tich_luy(s):
    """Thẻ sổ tiết kiệm tích lũy gửi góp (DCA) trực quan."""
    tt, con_lai = xac_dinh_trang_thai_so(s["ngay_dao_han"])
    tong_ngay = max((s["ngay_dao_han"] - s["ngay_bat_dau"]).days, 1)
    da_qua = max(min((date.today() - s["ngay_bat_dau"]).days, tong_ngay), 0)
    pct = round(da_qua / tong_ngay * 100.0, 1)
    nhan_ky = T(f"{s['so_thang']} tháng")
    nhan_con_lai = T(f"{max(con_lai, 0)} ngày")
    return (
        '<div class="book-card">'
        '<div class="book-top">'
        '<div>'
        f'<div class="book-name">{html.escape(T(s["ten_so"]))}</div>'
        f'<div class="book-meta">{s["lai_suat"]:.2f}% · {nhan_ky} · +{dinh_dang_tien(s["gop_hang_thang"])}/{T("Tháng").lower()}</div>'
        '</div>'
        f'{badge_trang_thai(tt)}'
        '</div>'
        '<div class="book-grid">'
        f'<div><div class="book-k">{T("Tổng vốn đã góp")}</div><div class="book-v">{dinh_dang_tien(s["tong_von_gop"])}</div></div>'
        f'<div><div class="book-k">{T("Tiền lãi")}</div><div class="book-v book-v-green">+{dinh_dang_tien(s["tong_lai"])}</div></div>'
        f'<div><div class="book-k">{T("Tổng tiền nhận dự kiến")}</div><div class="book-v">{dinh_dang_tien(s["so_du_cuoi_ky"])}</div></div>'
        '</div>'
        f'<div class="book-prog-bar"><div class="book-prog-fill" style="width:{pct}%"></div></div>'
        '<div class="book-foot">'
        f'<span>{s["ngay_bat_dau"].strftime("%d/%m/%Y")} → {s["ngay_dao_han"].strftime("%d/%m/%Y")}</span>'
        f'<span>{T("Còn lại")}: <b>{nhan_con_lai}</b></span>'
        '</div>'
        '</div>'
    )


def chon_trang(ten_trang):
    st.session_state.trang = ten_trang


# ============================================================
# 5. MODULE TÍNH TOÁN TÀI CHÍNH CHUẨN HÓA (ACTUAL/365 & FISHER)
# ============================================================

def xac_dinh_trang_thai_so(ngay_dao_han):
    """Phân loại trạng thái sổ theo ngày hiện tại."""
    con_lai = (ngay_dao_han - date.today()).days
    if con_lai < 0:
        return "Đã đáo hạn", con_lai
    if con_lai <= 30:
        return "Sắp đáo hạn", con_lai
    return "Đang hoạt động", con_lai


def suc_mua_sau_lam_phat(gia_tri, so_ngay, ty_le_lam_phat):
    """Quy đổi giá trị danh nghĩa tương lai về sức mua hiện tại theo tỷ lệ lạm phát năm."""
    so_nam = max(float(so_ngay), 0.0) / 365.0
    he_so = (1.0 + float(ty_le_lam_phat) / 100.0) ** so_nam
    return gia_tri / he_so if he_so > 0 else gia_tri


def tinh_lam_phat(tien_goc, lai_suat_danh_nghia, ty_le_lam_phat, so_nam, tan_suat=12):
    """
    Tính lãi suất thực theo công thức Fisher và sức mua thực tế sau lạm phát.
    (1 + r_thuc) = (1 + r_danh_nghia) / (1 + i_lam_phat)
    """
    r = float(lai_suat_danh_nghia) / 100.0
    inf = float(ty_le_lam_phat) / 100.0
    m = int(tan_suat)
    lai_suat_thuc = ((1.0 + r) / (1.0 + inf) - 1.0) * 100.0

    gia_tri_danh_nghia = float(tien_goc) * ((1.0 + r / m) ** (m * float(so_nam)))
    suc_mua_thuc = gia_tri_danh_nghia / ((1.0 + inf) ** float(so_nam))
    lai_danh_nghia = gia_tri_danh_nghia - float(tien_goc)
    lai_thuc = suc_mua_thuc - float(tien_goc)
    hao_hut = gia_tri_danh_nghia - suc_mua_thuc

    so_buoc = max(4, int(round(float(so_nam) * 2)))
    moc_nam = [round(float(so_nam) * i / so_buoc, 2) for i in range(so_buoc + 1)]
    ds_danh_nghia = [float(tien_goc) * ((1.0 + r / m) ** (m * t)) for t in moc_nam]
    ds_thuc = [v / ((1.0 + inf) ** t) for v, t in zip(ds_danh_nghia, moc_nam)]

    return {
        "lai_suat_thuc": lai_suat_thuc,
        "gia_tri_danh_nghia": gia_tri_danh_nghia,
        "suc_mua_thuc": suc_mua_thuc,
        "lai_danh_nghia": lai_danh_nghia,
        "lai_thuc": lai_thuc,
        "hao_hut_lam_phat": hao_hut,
        "moc_nam": moc_nam,
        "ds_danh_nghia": ds_danh_nghia,
        "ds_thuc": ds_thuc,
    }


def tinh_co_ky_han(tien_goc, lai_suat, ngay_bat_dau, so_thang,
                   cach_tra_lai, tan_suat, ten_so="", ma_so=None):
    """
    Tính toán tiền gửi có kỳ hạn theo cơ sở số ngày thực tế / 365.
    Đảm bảo phương trình: tien_goc + tong_lai == so_du_trong_so + lai_da_nhan_ngoai.
    """
    ngay_dao_han = them_thang(ngay_bat_dau, so_thang)
    lai_nam = lai_suat / 100.0
    tai_tuc = (cach_tra_lai == "Tái tục cả gốc và lãi")
    hang_thang = (cach_tra_lai == "Nhận lãi hàng tháng")

    khoang_thang = (
        {"Hàng tháng": 1, "Hàng quý": 3, "6 tháng một lần": 6, "Hàng năm": 12}[tan_suat]
        if tai_tuc else 1
    )

    so_du = float(tien_goc)
    tong_lai = 0.0
    lai_da_tra = 0.0
    bang_lich = []
    chuoi_thoi_gian = [(ngay_bat_dau, so_du, so_du)]

    ngay_hien_tai = ngay_bat_dau
    ky = 0

    while ngay_hien_tai < ngay_dao_han:
        ky += 1
        ngay_tiep_theo = min(them_thang(ngay_bat_dau, ky * khoang_thang), ngay_dao_han)
        so_ngay = (ngay_tiep_theo - ngay_hien_tai).days
        so_du_dau_ky = so_du

        if tai_tuc:
            tien_lai = so_du * lai_nam * so_ngay / 365.0
            so_du += tien_lai
            tong_lai += tien_lai
            so_du_cuoi_ky = so_du
            tong_tich_luy = so_du
        elif hang_thang:
            tien_lai = tien_goc * lai_nam * so_ngay / 365.0
            lai_da_tra += tien_lai
            tong_lai += tien_lai
            so_du_cuoi_ky = float(tien_goc)
            tong_tich_luy = float(tien_goc) + lai_da_tra
        else:
            tien_lai = tien_goc * lai_nam * so_ngay / 365.0
            tong_lai += tien_lai
            la_ky_cuoi = (ngay_tiep_theo == ngay_dao_han)
            so_du_cuoi_ky = (float(tien_goc) + tong_lai) if la_ky_cuoi else float(tien_goc)
            tong_tich_luy = float(tien_goc) + tong_lai

        bang_lich.append({
            "Kỳ": ky,
            "Từ ngày": ngay_hien_tai.strftime("%d/%m/%Y"),
            "Đến ngày": ngay_tiep_theo.strftime("%d/%m/%Y"),
            "Số ngày": so_ngay,
            "Số dư đầu kỳ": so_du_dau_ky,
            "Tiền lãi": tien_lai,
            "Lãi đã trả": tien_lai if hang_thang else 0.0,
            "Số dư cuối kỳ": so_du_cuoi_ky,
        })
        chuoi_thoi_gian.append((ngay_tiep_theo, so_du_cuoi_ky, tong_tich_luy))
        ngay_hien_tai = ngay_tiep_theo

    if tai_tuc:
        so_du_trong_so = so_du
        lai_da_nhan_ngoai = 0.0
        tong_lai = so_du - tien_goc
    elif hang_thang:
        so_du_trong_so = float(tien_goc)
        lai_da_nhan_ngoai = lai_da_tra
    else:
        so_du_trong_so = float(tien_goc) + tong_lai
        lai_da_nhan_ngoai = 0.0

    tong_nhan = so_du_trong_so + lai_da_nhan_ngoai

    return {
        "id": ma_so,
        "ten_so": ten_so or f"Sổ {so_thang} tháng",
        "tien_goc": float(tien_goc),
        "lai_suat": float(lai_suat),
        "so_thang": int(so_thang),
        "ngay_bat_dau": ngay_bat_dau,
        "ngay_dao_han": ngay_dao_han,
        "cach_tra_lai": cach_tra_lai,
        "tan_suat": tan_suat,
        "tong_lai": tong_lai,
        "lai_da_nhan_ngoai": lai_da_nhan_ngoai,
        "so_du_trong_so": so_du_trong_so,
        "tien_dao_han": so_du_trong_so,
        "tong_nhan": tong_nhan,
        "bang_lich": bang_lich,
        "chuoi_thoi_gian": chuoi_thoi_gian,
    }


def tinh_tich_luy(von_ban_dau, gop_hang_thang, lai_suat, ngay_bat_dau, so_thang,
                  thoi_diem_gop="Góp đầu tháng", ten_so="", ma_so=None):
    """
    Tính toán Tiết kiệm tích lũy gửi góp định kỳ (DCA) theo số ngày thực tế / 365.
    Đảm bảo phương trình: tong_von_gop + tong_lai == so_du_cuoi_ky.
    """
    ngay_dao_han = them_thang(ngay_bat_dau, so_thang)
    lai_nam = float(lai_suat) / 100.0
    so_du = float(von_ban_dau)
    von_luy_ke = float(von_ban_dau)
    tong_lai = 0.0
    bang_lich = []
    chuoi_thoi_gian = [(ngay_bat_dau, so_du, von_luy_ke)]

    ngay_hien_tai = ngay_bat_dau
    for ky in range(1, int(so_thang) + 1):
        ngay_tiep_theo = them_thang(ngay_bat_dau, ky)
        so_ngay = (ngay_tiep_theo - ngay_hien_tai).days
        so_du_dau_ky = so_du

        if thoi_diem_gop == "Góp đầu tháng":
            so_du_tinh_lai = so_du + float(gop_hang_thang)
            tien_lai = so_du_tinh_lai * lai_nam * so_ngay / 365.0
            so_du = so_du_tinh_lai + tien_lai
        else:
            tien_lai = so_du * lai_nam * so_ngay / 365.0
            so_du = so_du + tien_lai + float(gop_hang_thang)

        von_luy_ke += float(gop_hang_thang)
        tong_lai += tien_lai

        bang_lich.append({
            "Kỳ": ky,
            "Từ ngày": ngay_hien_tai.strftime("%d/%m/%Y"),
            "Đến ngày": ngay_tiep_theo.strftime("%d/%m/%Y"),
            "Số ngày": so_ngay,
            "Số dư đầu kỳ": so_du_dau_ky,
            "Tiền góp": float(gop_hang_thang),
            "Tiền lãi": tien_lai,
            "Số dư cuối kỳ": so_du,
        })
        chuoi_thoi_gian.append((ngay_tiep_theo, so_du, von_luy_ke))
        ngay_hien_tai = ngay_tiep_theo

    return {
        "id": ma_so,
        "ten_so": ten_so or f"Tích lũy {so_thang} tháng",
        "von_ban_dau": float(von_ban_dau),
        "gop_hang_thang": float(gop_hang_thang),
        "tong_von_gop": von_luy_ke,
        "lai_suat": float(lai_suat),
        "so_thang": int(so_thang),
        "ngay_bat_dau": ngay_bat_dau,
        "ngay_dao_han": ngay_dao_han,
        "thoi_diem_gop": thoi_diem_gop,
        "tong_lai": tong_lai,
        "so_du_cuoi_ky": so_du,
        "tien_dao_han": so_du,
        "bang_lich": bang_lich,
        "chuoi_thoi_gian": chuoi_thoi_gian,
    }


def tinh_bac_thang_ky_han(tong_von, ngay_bat_dau, ds_ky_han, cach_tra_lai="Nhận lãi cuối kỳ"):
    """Tính toán chiến lược bậc thang kỳ hạn (CD Ladder) chia đều vốn."""
    cac_ky = sorted(int(k) for k in ds_ky_han)
    so_bac = len(cac_ky)
    von_moi_bac = float(tong_von) / so_bac
    cac_so = []
    for idx, ky in enumerate(cac_ky, 1):
        ls = float(LAI_SUAT_MAU[ky])
        so = tinh_co_ky_han(
            von_moi_bac, ls, ngay_bat_dau, ky,
            cach_tra_lai, "Hàng tháng",
            ten_so=f"{T('Bậc thang')} #{idx} ({ky} {T('tháng')})"
        )
        cac_so.append(so)

    ls_tb = sum(s["lai_suat"] for s in cac_so) / so_bac
    ls_ngan_nhat = float(LAI_SUAT_MAU[cac_ky[0]])
    return {
        "cac_so": cac_so,
        "so_bac": so_bac,
        "von_moi_bac": von_moi_bac,
        "lai_suat_tb": ls_tb,
        "chenh_lai_suat": ls_tb - ls_ngan_nhat,
        "tong_lai": sum(s["tong_lai"] for s in cac_so),
        "tong_nhan": sum(s["tong_nhan"] for s in cac_so),
    }


def tinh_rut_truoc_han(so_tiet_kiem, ngay_rut, lai_suat_rut):
    """Tính toán tác động tài chính khi rút tiền trước hạn."""
    so_ngay = max((ngay_rut - so_tiet_kiem["ngay_bat_dau"]).days, 0)
    tien_goc = so_tiet_kiem["tien_goc"]
    lai_rut_duoc_huong = tien_goc * (lai_suat_rut / 100.0) * so_ngay / 365.0
    lai_theo_goc_cung_ngay = tien_goc * (so_tiet_kiem["lai_suat"] / 100.0) * so_ngay / 365.0
    lai_bi_giam = max(lai_theo_goc_cung_ngay - lai_rut_duoc_huong, 0.0)
    lai_da_tra = 0.0
    if so_tiet_kiem["cach_tra_lai"] == "Nhận lãi hàng tháng":
        lai_da_tra = sum(
            lai for (ngay, _, _), lai in zip(
                so_tiet_kiem["chuoi_thoi_gian"][1:],
                (ky["Lãi đã trả"] for ky in so_tiet_kiem["bang_lich"])
            ) if ngay <= ngay_rut
        )
    tong_nhan_lai = tien_goc + lai_rut_duoc_huong - lai_da_tra
    return {
        "so_ngay": so_ngay,
        "lai_suat_ban_dau": so_tiet_kiem["lai_suat"],
        "lai_suat_rut": lai_suat_rut,
        "tien_goc": tien_goc,
        "lai_rut": lai_rut_duoc_huong,
        "lai_bi_giam": lai_bi_giam,
        "tong_nhan": tong_nhan_lai,
        "lai_da_tra": lai_da_tra,
    }


def tinh_khong_ky_han(tien_goc, lai_suat, ngay_bat_dau, so_thang,
                      giao_dich, thay_doi_lai_suat):
    """
    Tính tiền gửi không kỳ hạn theo số dư thực tế từng ngày (actual/365).
    - Giao dịch cùng ngày: ưu tiên xử lý Gửi tiền trước Rút tiền.
    - Đảm bảo phương trình: von_goc_rong + tong_lai == so_du.
    """
    ngay_ket_thuc = them_thang(ngay_bat_dau, so_thang)

    giao_dich_theo_ngay = {}
    for gd in giao_dich:
        giao_dich_theo_ngay.setdefault(gd["ngay"], []).append(gd)

    ds_lai = sorted(thay_doi_lai_suat, key=lambda x: x["ngay"])
    idx_lai = 0
    lai_hien_tai = lai_suat / 100.0

    while idx_lai < len(ds_lai) and ds_lai[idx_lai]["ngay"] <= ngay_bat_dau:
        lai_hien_tai = ds_lai[idx_lai]["lai_suat"] / 100.0
        idx_lai += 1

    so_du = float(tien_goc)
    tong_gui_them = 0.0
    tong_rut = 0.0
    lai_tich_luy = 0.0
    tong_lai = 0.0

    lich_ngay = []
    lich_gd_chi_tiet = []
    chuoi_thoi_gian = [(ngay_bat_dau, so_du)]
    thang_th = {}
    ngay = ngay_bat_dau

    while ngay < ngay_ket_thuc:
        while idx_lai < len(ds_lai) and ds_lai[idx_lai]["ngay"] <= ngay:
            lai_hien_tai = ds_lai[idx_lai]["lai_suat"] / 100.0
            idx_lai += 1

        so_du_dau_ngay = so_du
        tien_gui = 0.0
        tien_rut = 0.0

        gd_trong_ngay = sorted(
            giao_dich_theo_ngay.get(ngay, []),
            key=lambda x: 0 if x["loai"] == "Gửi tiền" else 1
        )
        for gd in gd_trong_ngay:
            so_tien = float(gd["so_tien"])
            if gd["loai"] == "Gửi tiền":
                so_du += so_tien
                tien_gui += so_tien
                tong_gui_them += so_tien
            else:
                if so_tien > so_du + 0.5:
                    raise ValueError(
                        f"{T('Số tiền rút vượt quá số dư vào ngày')} {ngay.strftime('%d/%m/%Y')}"
                    )
                so_du = max(so_du - so_tien, 0.0)
                tien_rut += so_tien
                tong_rut += so_tien

            lich_gd_chi_tiet.append({
                "id": gd.get("id"),
                "ngay": ngay,
                "loai": gd["loai"],
                "so_tien": so_tien,
                "so_du_sau": so_du,
            })

        lai_ngay = so_du * lai_hien_tai / 365.0
        lai_tich_luy += lai_ngay
        tong_lai += lai_ngay

        chot_lai = (
            ngay.day == monthrange(ngay.year, ngay.month)[1]
            or ngay == ngay_ket_thuc - timedelta(days=1)
        )
        da_cong = 0.0
        if chot_lai:
            da_cong = lai_tich_luy
            so_du += lai_tich_luy
            lai_tich_luy = 0.0

        if chot_lai or gd_trong_ngay:
            chuoi_thoi_gian.append((ngay, so_du))

        t = thang_th.setdefault(
            ngay.strftime("%Y-%m"),
            {"gui": 0.0, "rut": 0.0, "lai": 0.0, "da_cong": 0.0, "so_du": 0.0}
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

    von_goc_rong = float(tien_goc) + tong_gui_them - tong_rut

    return {
        "tien_goc": float(tien_goc),
        "von_goc_rong": von_goc_rong,
        "tong_gui_them": tong_gui_them,
        "tong_rut": tong_rut,
        "lai_suat": float(lai_suat),
        "ngay_bat_dau": ngay_bat_dau,
        "ngay_ket_thuc": ngay_ket_thuc,
        "so_thang": int(so_thang),
        "tong_lai": tong_lai,
        "so_du": so_du,
        "lich_ngay": lich_ngay,
        "lich_thang": lich_thang,
        "lich_gd_chi_tiet": lich_gd_chi_tiet,
        "chuoi_thoi_gian": chuoi_thoi_gian,
    }


def tinh_muc_tieu(muc_tieu, hien_tai, gui_hang_thang, lai_suat,
                  thoi_diem_gop="Góp cuối tháng"):
    so_du = float(hien_tai)
    lai_thang = lai_suat / 100.0 / 12.0
    lich = []
    bieu_do = [so_du]
    thang = 0

    while so_du < muc_tieu and thang < 1200:
        if gui_hang_thang == 0 and so_du * lai_thang == 0:
            break
        if thoi_diem_gop == "Góp đầu tháng":
            so_du += gui_hang_thang
            tien_lai = so_du * lai_thang
            so_du += tien_lai
        else:
            tien_lai = so_du * lai_thang
            so_du += tien_lai + gui_hang_thang
        thang += 1
        lich.append({
            "Tháng": thang,
            "Tiền góp": gui_hang_thang,
            "Tiền lãi": tien_lai,
            "Tổng số dư": so_du
        })
        bieu_do.append(so_du)

    phan_tram = min((hien_tai / muc_tieu) * 100.0, 100.0) if muc_tieu > 0 else 0.0
    con_thieu = max(muc_tieu - hien_tai, 0.0)
    return {
        "muc_tieu": float(muc_tieu),
        "thoi_diem_gop": thoi_diem_gop,
        "hien_tai": float(hien_tai),
        "hang_thang": float(gui_hang_thang),
        "lai_suat": float(lai_suat),
        "phan_tram": phan_tram,
        "con_thieu": con_thieu,
        "dat_muc_tieu": so_du >= muc_tieu,
        "so_thang": thang,
        "so_du": so_du,
        "lich": lich,
        "bieu_do": bieu_do,
    }


def moc_thoi_gian(d):
    """Đổi date thành datetime để biểu đồ dùng trục thời gian đúng tỷ lệ."""
    return datetime(d.year, d.month, d.day)


def tong_hop_danh_muc(danh_sach_so, kkh, danh_sach_muc_tieu, danh_sach_tich_luy=None):
    """
    Tổng hợp số liệu Dashboard và Báo cáo bao gồm:
    - Sổ có kỳ hạn, Tài khoản không kỳ hạn và Sổ tiết kiệm tích lũy (DCA).
    - Phương trình bảo toàn: tong_goc + tong_lai == tong_so_du_trong_so + lai_da_nhan_ngoai.
    """
    danh_sach_tich_luy = danh_sach_tich_luy or []

    goc_ckh = sum(s["tien_goc"] for s in danh_sach_so)
    lai_ckh = sum(s["tong_lai"] for s in danh_sach_so)
    so_du_ckh = sum(s["so_du_trong_so"] for s in danh_sach_so)
    lai_da_nhan_ngoai = sum(s["lai_da_nhan_ngoai"] for s in danh_sach_so)

    goc_tl = sum(s["tong_von_gop"] for s in danh_sach_tich_luy)
    lai_tl = sum(s["tong_lai"] for s in danh_sach_tich_luy)
    so_du_tl = sum(s["so_du_cuoi_ky"] for s in danh_sach_tich_luy)

    goc_kkh = kkh["von_goc_rong"] if kkh else 0.0
    lai_kkh = kkh["tong_lai"] if kkh else 0.0
    so_du_kkh = kkh["so_du"] if kkh else 0.0

    tong_goc = goc_ckh + goc_tl + goc_kkh
    tong_lai = lai_ckh + lai_tl + lai_kkh
    tong_so_du_trong_so = so_du_ckh + so_du_tl + so_du_kkh
    tong_gia_tri_tiet_kiem = tong_so_du_trong_so + lai_da_nhan_ngoai

    tong_mt = sum(m["muc_tieu"] for m in danh_sach_muc_tieu)
    tong_co = sum(min(m["hien_tai"], m["muc_tieu"]) for m in danh_sach_muc_tieu)
    tien_do_mt = (tong_co / tong_mt * 100.0) if tong_mt > 0 else 0.0

    so_sap_dao_han = [
        s for s in list(danh_sach_so) + list(danh_sach_tich_luy)
        if xac_dinh_trang_thai_so(s["ngay_dao_han"])[0] == "Sắp đáo hạn"
    ]

    return {
        "goc_ckh": goc_ckh,
        "lai_ckh": lai_ckh,
        "so_du_ckh": so_du_ckh,
        "lai_da_nhan_ngoai": lai_da_nhan_ngoai,
        "goc_tl": goc_tl,
        "lai_tl": lai_tl,
        "so_du_tl": so_du_tl,
        "goc_kkh": goc_kkh,
        "lai_kkh": lai_kkh,
        "so_du_kkh": so_du_kkh,
        "tong_goc": tong_goc,
        "tong_lai": tong_lai,
        "tong_so_du_trong_so": tong_so_du_trong_so,
        "tong_gia_tri_tiet_kiem": tong_gia_tri_tiet_kiem,
        "so_luong_so": len(danh_sach_so) + len(danh_sach_tich_luy) + (1 if kkh else 0),
        "tien_do_mt": tien_do_mt,
        "so_sap_dao_han": so_sap_dao_han,
    }


def tong_hop_dong_thoi_gian(danh_sach_so, kkh, danh_sach_tich_luy=None):
    """Ghép đúng mốc thời gian thực tế của toàn bộ sổ có kỳ hạn, tích lũy và không kỳ hạn."""
    danh_sach_tich_luy = danh_sach_tich_luy or []
    cac_chuoi = []
    tap_ngay = set()

    for s in danh_sach_so:
        moc = [(d, val_so_du) for d, val_so_du, _ in s["chuoi_thoi_gian"]]
        cac_chuoi.append(moc)
        for d, _ in moc:
            tap_ngay.add(d)

    for s in danh_sach_tich_luy:
        moc = [(d, val_so_du) for d, val_so_du, _ in s["chuoi_thoi_gian"]]
        cac_chuoi.append(moc)
        for d, _ in moc:
            tap_ngay.add(d)

    if kkh:
        moc_kkh = kkh["chuoi_thoi_gian"]
        cac_chuoi.append(moc_kkh)
        for d, _ in moc_kkh:
            tap_ngay.add(d)

    if not tap_ngay:
        return [], []

    ds_ngay = sorted(tap_ngay)
    ds_gia_tri = []

    for d in ds_ngay:
        tong_tai_ngay = 0.0
        for moc in cac_chuoi:
            gia_tri_tai_d = 0.0
            for ngay_m, val_m in moc:
                if ngay_m <= d:
                    gia_tri_tai_d = val_m
                else:
                    break
            tong_tai_ngay += gia_tri_tai_d
        ds_gia_tri.append(quy_doi(tong_tai_ngay))

    return [moc_thoi_gian(d) for d in ds_ngay], ds_gia_tri


def dong_bo_kkh():
    """Chỉ tự động đồng bộ sau giao dịch nếu thông số hiện tại đang khớp kết quả."""
    if st.session_state.ket_qua_khong_ky_han is None or st.session_state.kkh_can_tinh_lai:
        return None
    ts = st.session_state.kkh_tham_so
    try:
        st.session_state.ket_qua_khong_ky_han = tinh_khong_ky_han(
            ts["tien_goc"], ts["lai_suat"], ts["ngay_bat_dau"],
            ts["so_thang"], st.session_state.giao_dich,
            st.session_state.thay_doi_lai_suat
        )
        return None
    except ValueError as loi:
        st.session_state.ket_qua_khong_ky_han = None
        return str(loi)


def kiem_tra_giao_dich(danh_sach):
    """Trả về thông báo lỗi nếu danh sách giao dịch làm số dư bị âm, ngược lại trả None."""
    ts = st.session_state.kkh_tham_so
    try:
        tinh_khong_ky_han(
            ts["tien_goc"], ts["lai_suat"], ts["ngay_bat_dau"], ts["so_thang"],
            danh_sach, st.session_state.thay_doi_lai_suat
        )
    except ValueError as loi:
        return str(loi)
    return None


def xoa_o_nhap_kkh():
    """Xóa toàn bộ ô nhập không kỳ hạn để đọc lại từ kkh_tham_so."""
    for k in list(st.session_state.keys()):
        if str(k).startswith("kkh_") and k not in ("kkh_tham_so", "kkh_can_tinh_lai"):
            del st.session_state[k]


def xoa_o_nhap_tien_kkh():
    """Chỉ xóa ô nhập vốn gốc không kỳ hạn khi đổi ngoại tệ hoặc tỷ giá."""
    for k in list(st.session_state.keys()):
        if str(k).startswith("kkh_goc_"):
            del st.session_state[k]


def xoa_o_nhap_theo_tien_to(tien_to):
    for k in list(st.session_state.keys()):
        if str(k).startswith(tien_to):
            del st.session_state[k]


# ============================================================
# 6. DỮ LIỆU MẪU PHỤC VỤ THUYẾT TRÌNH & KIỂM THỬ
# ============================================================

def nap_du_lieu_mau():
    """Nạp bộ dữ liệu mẫu đồng nhất cho toàn bộ ứng dụng SAVORA 5.0."""
    hom_nay = date.today()
    st.session_state.bo_dem_id = 1
    xoa_o_nhap_kkh()

    ngay_so_1 = them_thang(hom_nay, -2)
    ngay_so_2 = them_thang(hom_nay, -6) + timedelta(days=12)
    ngay_so_3 = them_thang(hom_nay, -3)

    so_1 = tinh_co_ky_han(
        150_000_000, 5.5, ngay_so_1, 12,
        "Tái tục cả gốc và lãi", "Hàng tháng",
        ten_so="Sổ tích lũy 12 tháng", ma_so=tao_id_moi()
    )
    so_2 = tinh_co_ky_han(
        80_000_000, 4.5, ngay_so_2, 6,
        "Nhận lãi cuối kỳ", "Hàng tháng",
        ten_so="Sổ dự phòng 6 tháng", ma_so=tao_id_moi()
    )
    so_3 = tinh_co_ky_han(
        120_000_000, 5.8, ngay_so_3, 24,
        "Nhận lãi hàng tháng", "Hàng tháng",
        ten_so="Sổ nhận lãi hàng tháng", ma_so=tao_id_moi()
    )
    st.session_state.danh_sach_so = [so_1, so_2, so_3]
    st.session_state.so_xem_truoc = None

    tl_1 = tinh_tich_luy(
        10_000_000, 3_000_000, 5.4, them_thang(hom_nay, -4), 12,
        thoi_diem_gop="Góp đầu tháng", ten_so="Tích lũy du lịch 12 tháng", ma_so=tao_id_moi()
    )
    tl_2 = tinh_tich_luy(
        20_000_000, 5_000_000, 5.8, them_thang(hom_nay, -2), 24,
        thoi_diem_gop="Góp đầu tháng", ten_so="Tích lũy học phí 24 tháng", ma_so=tao_id_moi()
    )
    st.session_state.danh_sach_tich_luy = [tl_1, tl_2]
    st.session_state.tl_xem_truoc = None

    ngay_kkh = hom_nay - timedelta(days=90)
    gd_mau = [
        {"id": tao_id_moi(), "ngay": ngay_kkh + timedelta(days=15), "loai": "Gửi tiền", "so_tien": 15_000_000.0},
        {"id": tao_id_moi(), "ngay": ngay_kkh + timedelta(days=45), "loai": "Gửi tiền", "so_tien": 10_000_000.0},
        {"id": tao_id_moi(), "ngay": ngay_kkh + timedelta(days=45), "loai": "Rút tiền", "so_tien": 8_000_000.0},
        {"id": tao_id_moi(), "ngay": ngay_kkh + timedelta(days=75), "loai": "Gửi tiền", "so_tien": 20_000_000.0},
        {"id": tao_id_moi(), "ngay": ngay_kkh + timedelta(days=120), "loai": "Rút tiền", "so_tien": 5_000_000.0},
    ]
    doi_lai_mau = [
        {"ngay": ngay_kkh + timedelta(days=60), "lai_suat": 0.75},
    ]
    st.session_state.giao_dich = gd_mau
    st.session_state.thay_doi_lai_suat = doi_lai_mau
    st.session_state.kkh_tham_so = {
        "tien_goc": 50_000_000.0,
        "lai_suat": 0.5,
        "ngay_bat_dau": ngay_kkh,
        "so_thang": 12
    }
    st.session_state.ket_qua_khong_ky_han = tinh_khong_ky_han(
        50_000_000.0, 0.5, ngay_kkh, 12, gd_mau, doi_lai_mau
    )
    st.session_state.kkh_can_tinh_lai = False

    st.session_state.ket_qua_so_sanh = {
        "goc": 100_000_000.0,
        "ckh": tinh_co_ky_han(100_000_000.0, 5.5, hom_nay, 12, "Nhận lãi cuối kỳ", "Hàng tháng"),
        "kkh": tinh_khong_ky_han(100_000_000.0, 0.5, hom_nay, 12, [], []),
    }

    mt_1 = tinh_muc_tieu(200_000_000.0, 120_000_000.0, 6_000_000.0, 5.5)
    mt_1.update({"id": tao_id_moi(), "ten": "Quỹ dự phòng khẩn cấp"})
    mt_2 = tinh_muc_tieu(45_000_000.0, 18_000_000.0, 3_000_000.0, 5.0)
    mt_2.update({"id": tao_id_moi(), "ten": "Mua thiết bị học tập"})
    st.session_state.danh_sach_muc_tieu = [mt_1, mt_2]

    st.session_state.hien_so_du = True
    st.session_state.thong_bao_demo = "Đã nạp dữ liệu mẫu thành công!"


def dat_lai_du_lieu():
    xoa_o_nhap_kkh()
    st.session_state.kkh_tham_so = dict(MAC_DINH_STATE["kkh_tham_so"])
    st.session_state.danh_sach_so = []
    st.session_state.so_xem_truoc = None
    st.session_state.danh_sach_tich_luy = []
    st.session_state.tl_xem_truoc = None
    st.session_state.giao_dich = []
    st.session_state.thay_doi_lai_suat = []
    st.session_state.ket_qua_khong_ky_han = None
    st.session_state.kkh_can_tinh_lai = False
    st.session_state.ket_qua_so_sanh = None
    st.session_state.danh_sach_muc_tieu = []
    st.session_state.hien_so_du = False
    st.session_state.thong_bao_demo = "Đã đặt lại toàn bộ dữ liệu."


# ============================================================
# 7. THANH ĐIỀU HƯỚNG (SIDEBAR NAVIGATION KHÔNG RADIO BUTTON)
# ============================================================

LOGO_SVG = f'<span style="color:#15803D;display:flex">{icon("gem", 26)}</span>'
NHOM_DANH_MUC = [
    ("Sản phẩm tiết kiệm", ["Tiết kiệm có kỳ hạn", "Tiết kiệm tích lũy", "Tiết kiệm không kỳ hạn"], True),
    ("Kế hoạch & Phân tích", ["Mục tiêu tiết kiệm", "Lịch đáo hạn", "So sánh tiết kiệm"], False),
    ("Công cụ & Báo cáo", ["Quy đổi ngoại tệ", "Báo cáo tài chính"], False),
]


def ve_nut_menu(ten_muc):
    dang_chon = (st.session_state.trang == ten_muc)
    tien_to = "nav_active_" if dang_chon else "nav_item_"
    st.button(
        T(ten_muc),
        key=f"{tien_to}{MA_TRANG[ten_muc][0]}",
        on_click=chon_trang,
        args=(ten_muc,),
        use_container_width=True
    )


with st.sidebar:
    st.markdown(
        f'<div class="sidebar-brand">{LOGO_SVG}'
        f'<span class="sidebar-brand-title">SAVORA</span>'
        f'<span class="sidebar-brand-ver">5.0</span></div>'
        f'<div class="sidebar-brand-sub">{T("Nền tảng mô phỏng tiết kiệm cá nhân")}</div>',
        unsafe_allow_html=True
    )

    with st.container(border=True):
        ve_nut_menu("Tổng quan")

    st.markdown(
        f'<div class="nav-group-label">{T("Danh mục")}</div>',
        unsafe_allow_html=True
    )

    for ten_nhom, ds_muc, mo_mac_dinh in NHOM_DANH_MUC:
        mo_san = mo_mac_dinh or (st.session_state.trang in ds_muc)
        with st.expander(T(ten_nhom), expanded=mo_san):
            for ten_muc in ds_muc:
                ve_nut_menu(ten_muc)

    st.markdown(
        f'<div class="nav-group-label">{T("Chế độ demo")}</div>',
        unsafe_allow_html=True
    )
    st.button(
        T("Nạp dữ liệu mẫu"),
        key="demo_load_sb",
        on_click=nap_du_lieu_mau,
        use_container_width=True
    )
    st.button(
        T("Đặt lại dữ liệu"),
        key="demo_reset_sb",
        on_click=dat_lai_du_lieu,
        use_container_width=True
    )

    st.divider()
    mo_cai_dat = (st.session_state.get("ma_tien", "VND") != "VND")
    with st.expander(T("Cài đặt"), expanded=mo_cai_dat):
        MA_TIEN = st.selectbox(
            T("Loại tiền tệ"),
            list(NGOAI_TE),
            format_func=lambda m: f"{m} - {T(NGOAI_TE[m]['ten'])}",
            key="ma_tien"
        )

        if st.session_state.get("_ma_tien_truoc") != MA_TIEN:
            st.session_state["_ma_tien_truoc"] = MA_TIEN
            xoa_o_nhap_tien_kkh()

        if MA_TIEN != "VND":
            if f"ty_gia_{MA_TIEN}" not in st.session_state:
                st.session_state[f"ty_gia_{MA_TIEN}"] = st.session_state.ty_gia[MA_TIEN]
            TY_GIA = st.number_input(
                f"{T('Tỷ giá')}: 1 {MA_TIEN} = ? VND",
                min_value=0.01,
                step=1.0,
                key=f"ty_gia_{MA_TIEN}"
            )
            if TY_GIA != st.session_state.ty_gia[MA_TIEN]:
                st.session_state.ty_gia[MA_TIEN] = TY_GIA
                xoa_o_nhap_tien_kkh()
            st.caption(T("Tỷ giá tham khảo (mô phỏng), không kết nối trực tuyến."))

        st.number_input(
            T("Lạm phát giả định (%/năm)"),
            min_value=0.0,
            max_value=50.0,
            step=0.1,
            key="lam_phat_gia_dinh"
        )

        st.selectbox(
            "Language / Ngôn ngữ",
            list(NGON_NGU.keys()),
            key="ngon_ngu",
            format_func=lambda ma: NGON_NGU[ma]
        )

    co_nn = NGON_NGU[st.session_state.ngon_ngu].split()[0]
    st.markdown(
        f'<div class="sidebar-meta-pill">'
        f'<span>{MA_TIEN}</span><span>·</span>'
        f'<span>{float(st.session_state.lam_phat_gia_dinh):.1f}%</span><span>·</span>'
        f'<span>{co_nn}</span></div>',
        unsafe_allow_html=True
    )
    st.caption(T("Phiên bản SAVORA 5.0"))

if st.session_state.thong_bao_demo:
    st.toast(T(st.session_state.thong_bao_demo))
    st.session_state.thong_bao_demo = None

trang = st.session_state.trang
LAM_PHAT_MAC_DINH = float(st.session_state.lam_phat_gia_dinh)

if MA_TIEN != "VND":
    st.warning(f"[{MA_TIEN}] {T('Cảnh báo ngoại tệ')}")


# ============================================================
# 8. TRANG TỔNG QUAN (DASHBOARD ĐỒNG NHẤT & KHÔNG TRÙNG LÃI)
# ============================================================

if trang == "Tổng quan":

    ds_so = st.session_state.danh_sach_so
    ds_tl = st.session_state.danh_sach_tich_luy
    kkh = None if st.session_state.kkh_can_tinh_lai else st.session_state.ket_qua_khong_ky_han
    ds_mt = st.session_state.danh_sach_muc_tieu
    th = tong_hop_danh_muc(ds_so, kkh, ds_mt, ds_tl)

    col_head, col_toggle = st.columns([4, 1.3])
    with col_head:
        st.markdown(
            f'<div class="greeting-sub">{T("Chào mừng trở lại,")}</div>'
            f'<div class="greeting-title">{T("Tài khoản mô phỏng SAVORA")}</div>',
            unsafe_allow_html=True
        )
    with col_toggle:
        st.write("")
        hien = st.toggle(T("Hiện số dư"), key="hien_so_du")

    if st.session_state.kkh_can_tinh_lai:
        st.warning(
            f"**{T('Tiết kiệm không kỳ hạn')}:** "
            f"{T('Thông số đã thay đổi. Vui lòng tính toán lại để cập nhật kết quả.')}"
        )

    def an_hien(so_vnd):
        return dinh_dang_tien(so_vnd) if hien else "••••••••"

    st.markdown(
        f"""
        <div class="hero-balance">
            <div class="hero-balance-content">
                <div class="hero-title">{T("Tổng giá trị tích lũy")}</div>
                <div class="hero-status">{T("Trạng thái")}: {T("Đang hoạt động")}</div>
                <div class="hero-amount">{an_hien(th["tong_gia_tri_tiet_kiem"])}</div>
                <div class="hero-sub-row">
                    <div>{icon("wallet", 16)} {T("Số dư dự kiến")}: <b>{an_hien(th["tong_so_du_trong_so"])}</b></div>
                    <div>{icon("percent", 16)} {T("Lãi đã nhận định kỳ")}: <b>{an_hien(th["lai_da_nhan_ngoai"])}</b></div>
                </div>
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

    if th["so_sap_dao_han"]:
        col_al, col_al_btn = st.columns([4, 1.3])
        with col_al:
            ten_cac_so = ", ".join(T(s["ten_so"]) for s in th["so_sap_dao_han"])
            st.warning(f"**{T('Cảnh báo đáo hạn')}:** {T('Có sổ tiết kiệm sắp đáo hạn trong 30 ngày tới')} ({ten_cac_so}).")
        with col_al_btn:
            st.button(
                T("Xem lịch đáo hạn"),
                key="btn_xem_dh_ov",
                on_click=chon_trang,
                args=("Lịch đáo hạn",),
                use_container_width=True
            )

    so_gd_hien_thi = len(kkh["lich_gd_chi_tiet"]) if kkh else len(st.session_state.giao_dich)
    st.markdown(f'<div class="section-title">{T("Tổng quan tài chính")}</div>', unsafe_allow_html=True)
    r1 = st.columns(3, gap="medium")
    with r1[0]:
        st.markdown(ve_the_tong_quan("coins", "Tổng tiền gốc", an_hien(th["tong_goc"])), unsafe_allow_html=True)
    with r1[1]:
        st.markdown(ve_the_tong_quan("percent", "Tổng tiền lãi", an_hien(th["tong_lai"])), unsafe_allow_html=True)
    with r1[2]:
        st.markdown(ve_the_tong_quan("wallet", "Số dư dự kiến", an_hien(th["tong_so_du_trong_so"])), unsafe_allow_html=True)

    r2 = st.columns(3, gap="medium")
    with r2[0]:
        st.markdown(ve_the_tong_quan("folder", "Sổ tiết kiệm mô phỏng", str(th["so_luong_so"])), unsafe_allow_html=True)
    with r2[1]:
        st.markdown(ve_the_tong_quan("arrow-right-left", "Tổng số giao dịch", str(so_gd_hien_thi)), unsafe_allow_html=True)
    with r2[2]:
        st.markdown(
            ve_the_tong_quan("target", "Tiến độ mục tiêu tiết kiệm", f"{th['tien_do_mt']:.1f}%",
                             f"{len(ds_mt)} {T('Mục tiêu')}" if ds_mt else ""),
            unsafe_allow_html=True
        )

    st.markdown(f'<div class="section-title">{T("Chức năng ưa thích")}</div>', unsafe_allow_html=True)
    loi_tat = [
        "Tiết kiệm có kỳ hạn", "Tiết kiệm tích lũy", "Tiết kiệm không kỳ hạn",
        "Lịch đáo hạn", "So sánh tiết kiệm", "Mục tiêu tiết kiệm",
    ]
    for dau in (0, 3):
        cols = st.columns(3, gap="medium")
        for cot, ten in zip(cols, loi_tat[dau:dau + 3]):
            cot.button(
                T(ten),
                key=f"tat_{MA_TRANG[ten][0]}",
                on_click=chon_trang,
                args=(ten,),
                use_container_width=True
            )

    st.markdown(f'<div class="section-title">{T("Biểu đồ phân tích tài sản")}</div>', unsafe_allow_html=True)
    if ds_so or ds_tl or kkh:
        col_c1, col_c2 = st.columns([1.2, 1], gap="medium")

        with col_c1:
            with st.container(border=True):
                st.markdown(
                    f'<div class="chart-title">{T("Biểu đồ biến động số dư")} — {T("Số dư dự kiến")} ({MA_TIEN})</div>',
                    unsafe_allow_html=True
                )
                moc_ngay, gia_tri_moc = tong_hop_dong_thoi_gian(ds_so, kkh, ds_tl)
                cot_x = T("Mốc thời gian")
                cot_y = f"{T('Số dư dự kiến')} ({MA_TIEN})"
                st.area_chart(
                    {cot_x: moc_ngay, cot_y: gia_tri_moc},
                    x=cot_x,
                    y=cot_y,
                    color=MAU_BIEU_DO,
                    height=265
                )

        with col_c2:
            with st.container(border=True):
                st.markdown(
                    f'<div class="chart-title">{T("Biểu đồ cơ cấu tiền tiết kiệm")} ({MA_TIEN})</div>',
                    unsafe_allow_html=True
                )
                cot_x = T("Hạng mục")
                cot_y = f"{T('Giá trị')} ({MA_TIEN})"
                st.bar_chart(
                    {
                        cot_x: [
                            T("Số dư có kỳ hạn"),
                            T("Số dư tích lũy"),
                            T("Số dư không kỳ hạn"),
                            T("Lãi đã nhận định kỳ"),
                        ],
                        cot_y: [
                            quy_doi(th["so_du_ckh"]),
                            quy_doi(th["so_du_tl"]),
                            quy_doi(th["so_du_kkh"]),
                            quy_doi(th["lai_da_nhan_ngoai"]),
                        ]
                    },
                    x=cot_x,
                    y=cot_y,
                    color=MAU_BIEU_DO,
                    height=265
                )
    else:
        with st.container(border=True):
            st.caption(T("Hãy mô phỏng hoặc nạp dữ liệu mẫu để xem biểu đồ phân tích tài sản tại đây."))
            st.button(
                T("Nạp dữ liệu mẫu"),
                key="demo_load_ov",
                type="primary",
                on_click=nap_du_lieu_mau
            )

    st.markdown(f'<div class="section-title">{T("Lịch sử giao dịch gần đây")}</div>', unsafe_allow_html=True)
    if kkh and kkh["lich_gd_chi_tiet"]:
        moi_nhat = sorted(kkh["lich_gd_chi_tiet"], key=lambda x: x["ngay"], reverse=True)[:8]
        bang_du_lieu([{
            "Ngày giao dịch": gd["ngay"].strftime("%d/%m/%Y"),
            "Loại giao dịch": ("+ " if gd["loai"] == "Gửi tiền" else "− ") + T(gd["loai"]),
            "Số tiền": dinh_dang_tien(gd["so_tien"]),
            "Số dư sau giao dịch": dinh_dang_tien(gd["so_du_sau"])
        } for gd in moi_nhat])
    elif st.session_state.giao_dich:
        moi_nhat = sorted(st.session_state.giao_dich, key=lambda x: x["ngay"], reverse=True)[:8]
        bang_du_lieu([{
            "Ngày giao dịch": gd["ngay"].strftime("%d/%m/%Y"),
            "Loại giao dịch": ("+ " if gd["loai"] == "Gửi tiền" else "− ") + T(gd["loai"]),
            "Số tiền": dinh_dang_tien(gd["so_tien"])
        } for gd in moi_nhat])
    else:
        st.markdown(
            f'<div class="empty-box"><div class="empty-icon">{icon("file-text", 30)}</div>'
            f'<div class="empty-text">{T("Bạn chưa có giao dịch nào.")}</div></div>',
            unsafe_allow_html=True
        )
        _, col_btn, _ = st.columns([2, 1.5, 2])
        with col_btn:
            st.write("")
            st.button(
                T("+ Tạo giao dịch mới"),
                type="primary",
                use_container_width=True,
                on_click=chon_trang,
                args=("Tiết kiệm không kỳ hạn",)
            )


# ============================================================
# 9. TIẾT KIỆM CÓ KỲ HẠN (TABS, THẺ SỔ TRỰC QUAN, SỬA TRỰC TIẾP, RÚT SỚM)
# ============================================================

elif trang == "Tiết kiệm có kỳ hạn":

    st.title(T("Tiết kiệm có kỳ hạn"))
    st.info(T("Lãi suất mẫu chỉ phục vụ mô phỏng, không cập nhật từ ngân hàng."))

    ds_so = st.session_state.danh_sach_so
    tab_ds, tab_tao, tab_ct = st.tabs([
        T("Danh sách sổ & Thẻ trực quan"),
        T("Tạo mới & Chỉnh sửa sổ"),
        T("Chi tiết sổ & Rút trước hạn"),
    ])

    with tab_ds:
        if ds_so:
            for i in range(0, len(ds_so), 2):
                cols = st.columns(2, gap="medium")
                for cot, s in zip(cols, ds_so[i:i + 2]):
                    with cot:
                        st.markdown(ve_the_so_co_ky_han(s), unsafe_allow_html=True)

            bang_ds_so = []
            for s in ds_so:
                tt, _ = xac_dinh_trang_thai_so(s["ngay_dao_han"])
                bang_ds_so.append({
                    "Tên sổ tiết kiệm": T(s["ten_so"]),
                    "Tiền gốc": dinh_dang_tien(s["tien_goc"]),
                    "Lãi suất năm": f"{s['lai_suat']:.2f}%",
                    "Kỳ hạn": f"{s['so_thang']} tháng",
                    "Hình thức nhận lãi": s["cach_tra_lai"],
                    "Ngày bắt đầu": s["ngay_bat_dau"].strftime("%d/%m/%Y"),
                    "Ngày đáo hạn": s["ngay_dao_han"].strftime("%d/%m/%Y"),
                    "Tiền lãi": dinh_dang_tien(s["tong_lai"]),
                    "Tổng giá trị nhận": dinh_dang_tien(s["tong_nhan"]),
                    "Trạng thái": tt,
                })
            bang_du_lieu(bang_ds_so)

            if len(ds_so) >= 2:
                ten_bieu_do = [f"{i}. {T(s['ten_so'])}" for i, s in enumerate(ds_so, 1)]
                with st.container(border=True):
                    st.markdown(
                        f'<div class="chart-title">{T("So sánh các sổ tiết kiệm đang có")} ({MA_TIEN})</div>',
                        unsafe_allow_html=True
                    )
                    st.bar_chart(
                        {
                            T("Tên sổ tiết kiệm"): ten_bieu_do,
                            T("Tiền gốc"): [quy_doi(s["tien_goc"]) for s in ds_so],
                            T("Tiền lãi"): [quy_doi(s["tong_lai"]) for s in ds_so],
                        },
                        x=T("Tên sổ tiết kiệm"),
                        y=[T("Tiền gốc"), T("Tiền lãi")],
                        color=[MAU_BIEU_DO, MAU_BIEU_DO_PHU],
                        height=260
                    )
        else:
            st.info(T("Chưa có sổ tiết kiệm nào được lưu."))

    with tab_tao:
        trai, phai = st.columns([1.15, 0.95], gap="large")

        with trai:
            st.subheader(T("Tạo sổ tiết kiệm mới"))
            ten_so = st.text_input(
                T("Tên sổ tiết kiệm"),
                value=f"{T('Sổ tích lũy 12 tháng')}",
                placeholder=T("Ví dụ: Sổ tiết kiệm 12 tháng"),
                key=f"ckh_ten_so_{st.session_state.ngon_ngu}"
            )
            tien_goc = nhap_tien(
                "Số tiền muốn gửi", 100_000_000, "ckh_goc",
                muc_nhanh=[10_000_000, 50_000_000, 100_000_000, 200_000_000, 500_000_000]
            )
            c_ngay, c_ky = st.columns(2)
            with c_ngay:
                ngay_gui = st.date_input(T("Ngày gửi tiền"), value=date.today(), key="ckh_ngay")
            with c_ky:
                ky_han = st.selectbox(
                    T("Kỳ hạn gửi"), list(LAI_SUAT_MAU), index=5,
                    format_func=lambda x: T(f"{x} tháng"), key="ckh_ky_han"
                )
            c_ls, c_cach = st.columns(2)
            with c_ls:
                lai_suat = st.number_input(
                    T("Lãi suất năm (%)"), min_value=0.0, max_value=100.0,
                    value=float(LAI_SUAT_MAU[ky_han]), step=0.1, key=f"ckh_ls_moi_{ky_han}"
                )
            with c_cach:
                cach_tra_lai = st.selectbox(
                    T("Hình thức nhận lãi"),
                    ["Nhận lãi cuối kỳ", "Nhận lãi hàng tháng", "Tái tục cả gốc và lãi"],
                    format_func=T, key="ckh_cach_moi"
                )
            tan_suat = st.selectbox(
                T("Tần suất tái đầu tư"),
                ["Hàng tháng", "Hàng quý", "6 tháng một lần", "Hàng năm"],
                format_func=T,
                disabled=(cach_tra_lai != "Tái tục cả gốc và lãi"),
                key="ckh_ts_moi"
            )

            b1, b2 = st.columns(2)
            with b1:
                nut_xem_truoc = st.button(T("Tính toán & Xem trước"), use_container_width=True)
            with b2:
                nut_luu_so = st.button(T("Lưu vào danh sách sổ"), type="primary", use_container_width=True)

            if nut_xem_truoc or nut_luu_so:
                if not ten_so.strip():
                    st.error(T("Vui lòng nhập tên sổ tiết kiệm."))
                elif tien_goc <= 0:
                    st.error(T("Số tiền gửi phải lớn hơn 0."))
                else:
                    kq_moi = tinh_co_ky_han(
                        tien_goc, lai_suat, ngay_gui, ky_han, cach_tra_lai, tan_suat,
                        ten_so=ten_so.strip(),
                        ma_so=tao_id_moi() if nut_luu_so else None
                    )
                    if nut_luu_so:
                        st.session_state.danh_sach_so.append(kq_moi)
                        st.session_state.so_xem_truoc = None
                        st.session_state.thong_bao_demo = "Đã lưu sổ tiết kiệm vào danh sách!"
                        st.rerun()
                    else:
                        st.session_state.so_xem_truoc = kq_moi
                        st.info(T("Đang xem trước (chưa lưu vào danh sách sổ)"))

        with phai:
            st.subheader(T("Bảng lãi suất tham khảo"))
            bang_du_lieu([
                {"Kỳ hạn": f"{k} tháng", "Lãi suất năm": f"{v:.2f}%"}
                for k, v in LAI_SUAT_MAU.items()
            ])

        if ds_so:
            st.divider()
            st.subheader(T("Chỉnh sửa sổ đang có"))
            lua_chon_sua = {
                s["id"]: f"{T(s['ten_so'])} ({dinh_dang_tien(s['tien_goc'])} · {s['lai_suat']:.2f}%)"
                for s in ds_so
            }
            id_sua = st.selectbox(
                T("Chọn sổ cần chỉnh sửa"),
                list(lua_chon_sua.keys()),
                format_func=lambda i: lua_chon_sua[i],
                key="ckh_id_sua"
            )
            so_ht = next(s for s in ds_so if s["id"] == id_sua)
            ds_cach = ["Nhận lãi cuối kỳ", "Nhận lãi hàng tháng", "Tái tục cả gốc và lãi"]
            ds_ts = ["Hàng tháng", "Hàng quý", "6 tháng một lần", "Hàng năm"]
            ds_ky = list(LAI_SUAT_MAU.keys())

            e1, e2 = st.columns(2, gap="large")
            with e1:
                ten_sua = st.text_input(
                    T("Tên sổ tiết kiệm"), value=T(so_ht["ten_so"]), key=f"sua_ckh_ten_{id_sua}"
                )
                goc_sua = nhap_tien(
                    "Số tiền muốn gửi", so_ht["tien_goc"], f"sua_ckh_goc_{id_sua}",
                    chinh_xac=True,
                    muc_nhanh=[50_000_000, 100_000_000, 200_000_000, 500_000_000]
                )
                ngay_sua = st.date_input(
                    T("Ngày gửi tiền"), value=so_ht["ngay_bat_dau"], key=f"sua_ckh_ngay_{id_sua}"
                )
            with e2:
                idx_ky = ds_ky.index(so_ht["so_thang"]) if so_ht["so_thang"] in ds_ky else 5
                ky_sua = st.selectbox(
                    T("Kỳ hạn gửi"), ds_ky, index=idx_ky,
                    format_func=lambda x: T(f"{x} tháng"), key=f"sua_ckh_ky_{id_sua}"
                )
                ls_sua = st.number_input(
                    T("Lãi suất năm (%)"), min_value=0.0, max_value=100.0,
                    value=float(so_ht["lai_suat"]), step=0.1, key=f"sua_ckh_ls_{id_sua}"
                )
                cach_sua = st.selectbox(
                    T("Hình thức nhận lãi"), ds_cach,
                    index=ds_cach.index(so_ht["cach_tra_lai"]),
                    format_func=T, key=f"sua_ckh_cach_{id_sua}"
                )
                ts_sua = st.selectbox(
                    T("Tần suất tái đầu tư"), ds_ts,
                    index=ds_ts.index(so_ht["tan_suat"]),
                    format_func=T,
                    disabled=(cach_sua != "Tái tục cả gốc và lãi"),
                    key=f"sua_ckh_ts_{id_sua}"
                )

            bu1, bu2 = st.columns(2)
            with bu1:
                if st.button(T("Cập nhật sổ tiết kiệm"), type="primary", use_container_width=True, key="btn_upd_ckh"):
                    if not ten_sua.strip():
                        st.error(T("Vui lòng nhập tên sổ tiết kiệm."))
                    elif goc_sua <= 0:
                        st.error(T("Số tiền gửi phải lớn hơn 0."))
                    else:
                        so_cap_nhat = tinh_co_ky_han(
                            goc_sua, ls_sua, ngay_sua, ky_sua, cach_sua, ts_sua,
                            ten_so=ten_sua.strip(), ma_so=id_sua
                        )
                        st.session_state.danh_sach_so = [
                            so_cap_nhat if s["id"] == id_sua else s for s in ds_so
                        ]
                        xoa_o_nhap_theo_tien_to(f"sua_ckh_goc_{id_sua}_")
                        st.session_state.thong_bao_demo = "Đã cập nhật sổ tiết kiệm!"
                        st.rerun()
            with bu2:
                if st.button(T("Xóa sổ đang chọn"), use_container_width=True, key="btn_del_ckh_edit"):
                    st.session_state.danh_sach_so = [s for s in ds_so if s["id"] != id_sua]
                    st.session_state.thong_bao_demo = "Đã xóa sổ tiết kiệm."
                    st.rerun()

    with tab_ct:
        kq_hien_thi = None
        xem_truoc = st.session_state.so_xem_truoc
        if ds_so:
            col_sel, col_del = st.columns([3.5, 1.2])
            with col_sel:
                lua_chon = {
                    s["id"]: f"{T(s['ten_so'])} ({dinh_dang_tien(s['tien_goc'])} · {s['lai_suat']:.2f}%)"
                    for s in ds_so
                }
                id_chon = st.selectbox(
                    T("Chọn sổ để xem chi tiết hoặc mô phỏng rút trước hạn"),
                    list(lua_chon.keys()),
                    format_func=lambda i: lua_chon[i],
                    key="ckh_chon_so"
                )
                kq_hien_thi = next(s for s in ds_so if s["id"] == id_chon)
            with col_del:
                st.write("")
                st.write("")
                if st.button(T("Xóa sổ đang chọn"), use_container_width=True, key="btn_del_ckh_ct"):
                    st.session_state.danh_sach_so = [s for s in ds_so if s["id"] != id_chon]
                    st.session_state.thong_bao_demo = "Đã xóa sổ tiết kiệm."
                    st.rerun()

        if xem_truoc:
            kq_hien_thi = xem_truoc
            c_pv1, c_pv2 = st.columns([3.5, 1.2])
            with c_pv1:
                st.info(T("Đang xem trước (chưa lưu vào danh sách sổ)"))
            with c_pv2:
                if st.button(f"✖ {T('Đóng chế độ xem trước')}", key="dong_xem_truoc", use_container_width=True):
                    st.session_state.so_xem_truoc = None
                    st.rerun()

        if kq_hien_thi:
            tt_so, _ = xac_dinh_trang_thai_so(kq_hien_thi["ngay_dao_han"])
            st.markdown(
                f"### {T('Kết quả khoản tiết kiệm')} — {html.escape(T(kq_hien_thi['ten_so']))} "
                f"{badge_trang_thai(tt_so)}",
                unsafe_allow_html=True
            )

            tong_ngay_so = (kq_hien_thi["ngay_dao_han"] - kq_hien_thi["ngay_bat_dau"]).days
            suc_mua_thuc_so = suc_mua_sau_lam_phat(kq_hien_thi["tong_nhan"], tong_ngay_so, LAM_PHAT_MAC_DINH)
            the_chi_so([
                ("Tiền gốc", dinh_dang_tien(kq_hien_thi["tien_goc"])),
                ("Tổng tiền lãi", dinh_dang_tien(kq_hien_thi["tong_lai"])),
                ("Tổng giá trị nhận", dinh_dang_tien(kq_hien_thi["tong_nhan"])),
                ("Sức mua quy đổi hiện tại", dinh_dang_tien(suc_mua_thuc_so)),
            ])
            st.caption(
                f"**{T('Ngày đáo hạn')}:** {kq_hien_thi['ngay_dao_han'].strftime('%d/%m/%Y')} · "
                f"**{T('Số dư còn trong sổ')}:** {dinh_dang_tien(kq_hien_thi['so_du_trong_so'])} · "
                f"**{T('Sức mua quy đổi hiện tại')}** ({T('ước tính theo lạm phát')} {LAM_PHAT_MAC_DINH:.1f}%)"
            )

            if kq_hien_thi["cach_tra_lai"] == "Nhận lãi hàng tháng":
                st.info(f"**{T('Lãi đã nhận định kỳ')}:** {dinh_dang_tien(kq_hien_thi['lai_da_nhan_ngoai'])}")

            with st.container(border=True):
                st.markdown(
                    f'<div class="chart-title">{T("Biểu đồ tăng trưởng tài sản")} ({MA_TIEN})</div>',
                    unsafe_allow_html=True
                )
                cot_x = T("Mốc thời gian")
                cot_y = f"{T('Tổng giá trị')} ({MA_TIEN})"
                st.line_chart(
                    {
                        cot_x: [moc_thoi_gian(d) for d, _, _ in kq_hien_thi["chuoi_thoi_gian"]],
                        cot_y: [quy_doi(tong_val) for _, _, tong_val in kq_hien_thi["chuoi_thoi_gian"]],
                    },
                    x=cot_x,
                    y=cot_y,
                    color=MAU_BIEU_DO,
                    height=260
                )

            st.subheader(T("Lịch tính lãi chi tiết"))
            bang_du_lieu(doi_bang(
                kq_hien_thi["bang_lich"],
                ["Số dư đầu kỳ", "Tiền lãi", "Lãi đã trả", "Số dư cuối kỳ"]
            ))

            st.divider()
            st.subheader(T("Mô phỏng rút tiền trước hạn"))
            a, b = st.columns(2)
            ngay_min = kq_hien_thi["ngay_bat_dau"]
            ngay_max = max(ngay_min, kq_hien_thi["ngay_dao_han"] - timedelta(days=1))
            ngay_rut_mac_dinh = min(ngay_min + timedelta(days=30), ngay_max)
            khoa_rut = f"{kq_hien_thi['id']}_{ngay_min}_{ngay_max}"

            with a:
                ngay_rut = st.date_input(
                    T("Ngày muốn rút tiền"),
                    value=ngay_rut_mac_dinh,
                    min_value=ngay_min,
                    max_value=ngay_max,
                    key=f"rut_ngay_{khoa_rut}"
                )
            with b:
                lai_rut = st.number_input(
                    T("Lãi suất rút trước hạn (%/năm)"),
                    min_value=0.0, max_value=100.0, value=0.1, step=0.05,
                    key=f"rut_ls_{khoa_rut}"
                )

            kq_rut = tinh_rut_truoc_han(kq_hien_thi, ngay_rut, lai_rut)
            the_chi_so([
                ("Số ngày đã gửi", T(f"{kq_rut['so_ngay']} ngày")),
                ("Lãi suất ban đầu", f"{kq_rut['lai_suat_ban_dau']:.2f}%"),
                ("Lãi rút trước hạn", dinh_dang_tien(kq_rut["lai_rut"])),
                ("Tổng tiền nhận lại", dinh_dang_tien(kq_rut["tong_nhan"])),
            ])
            if kq_hien_thi["cach_tra_lai"] == "Nhận lãi hàng tháng":
                st.markdown(
                    f"**{T('Tiền gốc')}** {dinh_dang_tien(kq_rut['tien_goc'])} "
                    f"+ **{T('Lãi rút trước hạn')}** {dinh_dang_tien(kq_rut['lai_rut'])} "
                    f"− **{T('Lãi đã nhận định kỳ')}** {dinh_dang_tien(kq_rut['lai_da_tra'])} "
                    f"= **{T('Tổng tiền nhận lại')}** {dinh_dang_tien(kq_rut['tong_nhan'])}"
                )
            st.info(
                f"**{T('Lãi bị giảm so với lãi gốc')}:** {dinh_dang_tien(kq_rut['lai_bi_giam'])}. "
                f"{T('Giải thích rút trước hạn')}"
            )
            if kq_hien_thi["cach_tra_lai"] == "Nhận lãi hàng tháng":
                st.warning(T("Lưu ý nhận lãi hàng tháng khi rút sớm"))
        else:
            st.info(T("Chưa có sổ tiết kiệm nào được lưu."))


# ============================================================
# 10. TIẾT KIỆM KHÔNG KỲ HẠN (TABS GỌN GÀNG + CHIP CHỌN NHANH)
# ============================================================

elif trang == "Tiết kiệm không kỳ hạn":

    st.title(T("Tiết kiệm không kỳ hạn"))
    st.info(T("Lãi tính theo số dư mỗi ngày (365 ngày/năm), cộng vào cuối tháng."))

    ts = st.session_state.kkh_tham_so
    for khoa_o, gia_tri_o in (("kkh_ngay", ts["ngay_bat_dau"]),
                              ("kkh_ls", float(ts["lai_suat"])),
                              ("kkh_so_thang", int(ts["so_thang"]))):
        if khoa_o not in st.session_state:
            st.session_state[khoa_o] = gia_tri_o

    tab_kkh_kq, tab_kkh_gd, tab_kkh_ls = st.tabs([
        T("Thiết lập & Kết quả"),
        T("Quản lý giao dịch"),
        T("Điều chỉnh lãi suất"),
    ])

    with tab_kkh_kq:
        a, b = st.columns(2, gap="large")
        with a:
            tien_goc = nhap_tien(
                "Số tiền ban đầu", ts["tien_goc"], "kkh_goc", chinh_xac=True,
                muc_nhanh=[10_000_000, 50_000_000, 100_000_000, 200_000_000]
            )
            ngay_gui = st.date_input(T("Ngày bắt đầu"), key="kkh_ngay")
        with b:
            lai_suat = st.number_input(
                T("Lãi suất năm (%)"), min_value=0.0, max_value=100.0,
                step=0.05, key="kkh_ls"
            )
            so_thang = st.number_input(
                T("Thời gian mô phỏng (tháng)"), min_value=1, max_value=120,
                key="kkh_so_thang"
            )

        st.session_state.kkh_tham_so = {
            "tien_goc": tien_goc if tien_goc > 0 else ts["tien_goc"],
            "lai_suat": lai_suat,
            "ngay_bat_dau": ngay_gui,
            "so_thang": int(so_thang),
        }

        kq_cu = st.session_state.ket_qua_khong_ky_han
        if kq_cu is not None:
            st.session_state.kkh_can_tinh_lai = (
                tien_goc <= 0
                or abs(kq_cu["tien_goc"] - float(tien_goc)) > 0.5
                or abs(kq_cu["lai_suat"] - float(lai_suat)) > 1e-9
                or kq_cu["ngay_bat_dau"] != ngay_gui
                or int(kq_cu["so_thang"]) != int(so_thang)
            )
        else:
            st.session_state.kkh_can_tinh_lai = False

        ngay_ket_thuc = them_thang(ngay_gui, int(so_thang))

        gd_ngoai_khoang = [
            gd for gd in st.session_state.giao_dich
            if not (ngay_gui <= gd["ngay"] < ngay_ket_thuc)
        ]
        if gd_ngoai_khoang:
            st.warning(
                f"{len(gd_ngoai_khoang)} {T('giao dịch đang nằm ngoài thời gian mô phỏng mới và sẽ không được tính.')}"
            )

        if st.button(T("Tính toán tiền gửi không kỳ hạn"), type="primary", use_container_width=True):
            if tien_goc <= 0:
                st.error(T("Số tiền gửi phải lớn hơn 0."))
            else:
                try:
                    st.session_state.ket_qua_khong_ky_han = tinh_khong_ky_han(
                        tien_goc, lai_suat, ngay_gui, int(so_thang),
                        st.session_state.giao_dich, st.session_state.thay_doi_lai_suat
                    )
                    st.session_state.kkh_can_tinh_lai = False
                    st.rerun()
                except ValueError as loi:
                    st.session_state.ket_qua_khong_ky_han = None
                    st.session_state.kkh_can_tinh_lai = False
                    st.error(str(loi))

        kq = st.session_state.ket_qua_khong_ky_han
        if st.session_state.kkh_can_tinh_lai:
            st.warning(T("Thông số đã thay đổi. Vui lòng tính toán lại để cập nhật kết quả."))
        elif kq:
            st.subheader(T("Kết quả tiết kiệm"))
            the_chi_so([
                ("Vốn gốc ròng", dinh_dang_tien(kq["von_goc_rong"])),
                ("Tổng tiền lãi", dinh_dang_tien(kq["tong_lai"])),
                ("Số dư cuối kỳ", dinh_dang_tien(kq["so_du"])),
            ])

            with st.container(border=True):
                st.markdown(
                    f'<div class="chart-title">{T("Biểu đồ biến động số dư")} ({MA_TIEN})</div>',
                    unsafe_allow_html=True
                )
                cot_x = T("Mốc thời gian")
                cot_y = f"{T('Số dư')} ({MA_TIEN})"
                st.line_chart(
                    {
                        cot_x: [moc_thoi_gian(d) for d, _ in kq["chuoi_thoi_gian"]],
                        cot_y: [quy_doi(v) for _, v in kq["chuoi_thoi_gian"]],
                    },
                    x=cot_x,
                    y=cot_y,
                    color=MAU_BIEU_DO,
                    height=260
                )

            st.subheader(T("Bảng tổng hợp lãi theo tháng"))
            bang_du_lieu(doi_bang(kq["lich_thang"], [
                "Tiền gửi", "Tiền rút", "Lãi phát sinh", "Lãi đã cộng", "Số dư cuối tháng"
            ]))

            with st.expander(T("Xem chi tiết từng ngày")):
                bang_du_lieu(doi_bang(kq["lich_ngay"], [
                    "Số dư đầu ngày", "Tiền gửi", "Tiền rút",
                    "Lãi trong ngày", "Lãi được cộng", "Số dư cuối ngày"
                ]))

    with tab_kkh_gd:
        with st.form("form_giao_dich", clear_on_submit=True):
            c1, c2, c3 = st.columns(3)
            with c1:
                ngay_gd = st.date_input(T("Ngày giao dịch"), value=ngay_gui)
            with c2:
                loai_gd = st.selectbox(T("Loại giao dịch"), ["Gửi tiền", "Rút tiền"], format_func=T)
            with c3:
                chuoi_tien = st.text_input(
                    f"{T('Số tiền giao dịch')} ({MA_TIEN})",
                    value=gia_tri_goi_y(1_000_000),
                    key=f"gd_tien_{MA_TIEN}"
                )

            if st.form_submit_button(T("Thêm giao dịch"), type="primary"):
                so_doc = phan_tich_so(chuoi_tien)
                so_vnd = round(so_doc, NGOAI_TE[MA_TIEN]["le"]) * TY_GIA if so_doc else 0.0
                if not ngay_gui <= ngay_gd < ngay_ket_thuc:
                    st.error(T("Ngày giao dịch nằm ngoài thời gian mô phỏng."))
                elif so_vnd <= 0:
                    st.error(T("Số tiền giao dịch phải lớn hơn 0."))
                else:
                    gd_moi = {
                        "id": tao_id_moi(),
                        "ngay": ngay_gd,
                        "loai": loai_gd,
                        "so_tien": so_vnd
                    }
                    loi_gd = kiem_tra_giao_dich(st.session_state.giao_dich + [gd_moi])
                    if loi_gd:
                        st.error(loi_gd)
                    else:
                        st.session_state.giao_dich.append(gd_moi)
                        dong_bo_kkh()
                        st.success(f"{T('Đã thêm:')} {T(loai_gd)} {dinh_dang_tien(so_vnd)}")

        if st.session_state.giao_dich:
            kq_tam = st.session_state.ket_qua_khong_ky_han
            if kq_tam and not st.session_state.kkh_can_tinh_lai and kq_tam["lich_gd_chi_tiet"]:
                bang_du_lieu([{
                    "Ngày": gd["ngay"].strftime("%d/%m/%Y"),
                    "Loại giao dịch": ("+ " if gd["loai"] == "Gửi tiền" else "− ") + T(gd["loai"]),
                    "Số tiền": dinh_dang_tien(gd["so_tien"]),
                    "Số dư sau giao dịch": dinh_dang_tien(gd["so_du_sau"])
                } for gd in kq_tam["lich_gd_chi_tiet"]])
            else:
                bang_du_lieu([{
                    "Ngày": gd["ngay"].strftime("%d/%m/%Y"),
                    "Loại giao dịch": ("+ " if gd["loai"] == "Gửi tiền" else "− ") + T(gd["loai"]),
                    "Số tiền": dinh_dang_tien(gd["so_tien"]),
                } for gd in sorted(st.session_state.giao_dich, key=lambda x: x["ngay"])])

            with st.expander(T("Chỉnh sửa hoặc xóa từng giao dịch")):
                ds_gd_sx = sorted(st.session_state.giao_dich, key=lambda x: x["ngay"])
                nhan_gd = {
                    gd["id"]: f"{gd['ngay'].strftime('%d/%m/%Y')} · {T(gd['loai'])} · {dinh_dang_tien(gd['so_tien'])}"
                    for gd in ds_gd_sx
                }
                id_gd_chon = st.selectbox(
                    T("Chọn giao dịch"),
                    list(nhan_gd.keys()),
                    format_func=lambda i: nhan_gd[i],
                    key="kkh_chon_gd"
                )
                gd_ht = next(g for g in ds_gd_sx if g["id"] == id_gd_chon)
                e1, e2, e3 = st.columns(3)
                with e1:
                    ngay_sua = st.date_input(T("Ngày giao dịch"), value=gd_ht["ngay"], key=f"sua_ngay_{id_gd_chon}")
                with e2:
                    loai_sua = st.selectbox(
                        T("Loại giao dịch"), ["Gửi tiền", "Rút tiền"],
                        index=0 if gd_ht["loai"] == "Gửi tiền" else 1,
                        format_func=T, key=f"sua_loai_{id_gd_chon}"
                    )
                with e3:
                    tien_sua_str = st.text_input(
                        f"{T('Số tiền giao dịch')} ({MA_TIEN})",
                        value=viet_so(quy_doi(gd_ht["so_tien"]), NGOAI_TE[MA_TIEN]["le"]),
                        key=f"sua_tien_{id_gd_chon}_{MA_TIEN}"
                    )

                b_luu, b_xoa = st.columns(2)
                with b_luu:
                    if st.button(T("Lưu thay đổi"), type="primary", use_container_width=True):
                        so_moi = phan_tich_so(tien_sua_str)
                        so_vnd_moi = round(so_moi, NGOAI_TE[MA_TIEN]["le"]) * TY_GIA if so_moi else 0.0
                        if not ngay_gui <= ngay_sua < ngay_ket_thuc:
                            st.error(T("Ngày giao dịch nằm ngoài thời gian mô phỏng."))
                        elif so_vnd_moi <= 0:
                            st.error(T("Số tiền giao dịch phải lớn hơn 0."))
                        else:
                            gd_moi = {**gd_ht, "ngay": ngay_sua, "loai": loai_sua, "so_tien": so_vnd_moi}
                            ds_moi = [gd_moi if g["id"] == id_gd_chon else g
                                      for g in st.session_state.giao_dich]
                            loi_gd = kiem_tra_giao_dich(ds_moi)
                            if loi_gd:
                                st.error(loi_gd)
                            else:
                                st.session_state.giao_dich = ds_moi
                                dong_bo_kkh()
                                st.session_state.thong_bao_demo = "Đã cập nhật giao dịch."
                                st.rerun()
                with b_xoa:
                    if st.button(T("Xóa giao dịch này"), use_container_width=True):
                        ds_moi = [g for g in st.session_state.giao_dich if g["id"] != id_gd_chon]
                        loi_gd = kiem_tra_giao_dich(ds_moi)
                        if loi_gd:
                            st.error(loi_gd)
                        else:
                            st.session_state.giao_dich = ds_moi
                            dong_bo_kkh()
                            st.rerun()

            if st.button(T("Xóa toàn bộ giao dịch")):
                st.session_state.giao_dich = []
                dong_bo_kkh()
                st.rerun()
        else:
            st.info(T("Chưa có giao dịch nào."))

    with tab_kkh_ls:
        with st.form("form_doi_lai_suat", clear_on_submit=True):
            c1, c2 = st.columns(2)
            with c1:
                ngay_ap_dung = st.date_input(
                    T("Ngày bắt đầu áp dụng"),
                    value=min(ngay_gui + timedelta(days=30), ngay_ket_thuc - timedelta(days=1))
                )
            with c2:
                lai_moi = st.number_input(
                    T("Lãi suất mới (%/năm)"), min_value=0.0, max_value=100.0,
                    value=0.75, step=0.05
                )

            if st.form_submit_button(T("Thêm thay đổi lãi suất"), type="primary"):
                if not ngay_gui <= ngay_ap_dung < ngay_ket_thuc:
                    st.error(T("Ngày áp dụng nằm ngoài thời gian mô phỏng."))
                else:
                    st.session_state.thay_doi_lai_suat.append({"ngay": ngay_ap_dung, "lai_suat": lai_moi})
                    dong_bo_kkh()
                    st.success(T("Đã thêm thay đổi lãi suất."))

        if st.session_state.thay_doi_lai_suat:
            bang_du_lieu([{
                "Ngày hiệu lực": x["ngay"].strftime("%d/%m/%Y"),
                "Lãi suất mới": f'{x["lai_suat"]:.2f}%'
            } for x in sorted(st.session_state.thay_doi_lai_suat, key=lambda x: x["ngay"])])

            if st.button(T("Xóa toàn bộ thay đổi lãi suất")):
                st.session_state.thay_doi_lai_suat = []
                dong_bo_kkh()
                st.rerun()
        else:
            st.info(T("Chưa có thay đổi lãi suất."))


# ============================================================
# 11. TIẾT KIỆM TÍCH LŨY GỬI GÓP ĐỊNH KỲ (DCA - MỚI)
# ============================================================

elif trang == "Tiết kiệm tích lũy":

    st.title(T("Tiết kiệm tích lũy"))
    st.info(T("Mô phỏng gửi góp đều đặn hàng tháng (DCA), tính lãi theo số ngày thực tế / 365."))

    ds_tl = st.session_state.danh_sach_tich_luy
    tab_tl_ds, tab_tl_tao, tab_tl_ct = st.tabs([
        T("Danh sách sổ tích lũy"),
        T("Tạo & Chỉnh sửa sổ tích lũy"),
        T("Chi tiết & Lịch gửi góp"),
    ])

    with tab_tl_ds:
        if ds_tl:
            for i in range(0, len(ds_tl), 2):
                cols = st.columns(2, gap="medium")
                for cot, s in zip(cols, ds_tl[i:i + 2]):
                    with cot:
                        st.markdown(ve_the_so_tich_luy(s), unsafe_allow_html=True)

            bang_du_lieu([{
                "Tên sổ tích lũy": T(s["ten_so"]),
                "Số tiền khởi điểm": dinh_dang_tien(s["von_ban_dau"]),
                "Số tiền góp mỗi tháng": dinh_dang_tien(s["gop_hang_thang"]),
                "Kỳ hạn": f"{s['so_thang']} tháng",
                "Lãi suất năm": f"{s['lai_suat']:.2f}%",
                "Tổng vốn đã góp": dinh_dang_tien(s["tong_von_gop"]),
                "Tiền lãi": dinh_dang_tien(s["tong_lai"]),
                "Tổng tiền nhận dự kiến": dinh_dang_tien(s["so_du_cuoi_ky"]),
                "Ngày đáo hạn": s["ngay_dao_han"].strftime("%d/%m/%Y"),
            } for s in ds_tl])
        else:
            st.info(T("Chưa có sổ tích lũy nào được lưu."))

    with tab_tl_tao:
        st.subheader(T("Tạo sổ tích lũy mới"))
        c1, c2 = st.columns(2, gap="large")
        with c1:
            ten_tl = st.text_input(
                T("Tên sổ tích lũy"),
                value=T("Tích lũy du lịch 12 tháng"),
                key=f"tl_ten_{st.session_state.ngon_ngu}"
            )
            von_dau_tl = nhap_tien(
                "Số tiền khởi điểm", 10_000_000, "tl_von_dau", cho_phep_0=True,
                muc_nhanh=[5_000_000, 10_000_000, 20_000_000, 50_000_000]
            )
            gop_thang_tl = nhap_tien(
                "Số tiền góp mỗi tháng", 3_000_000, "tl_gop_thang", cho_phep_0=True,
                muc_nhanh=[1_000_000, 3_000_000, 5_000_000, 10_000_000]
            )
        with c2:
            ngay_tl = st.date_input(T("Ngày bắt đầu"), value=date.today(), key="tl_ngay_moi")
            ky_tl = st.selectbox(
                T("Kỳ hạn gửi"), [3, 6, 9, 12, 18, 24, 36, 48, 60], index=3,
                format_func=lambda x: T(f"{x} tháng"), key="tl_ky_moi"
            )
            ls_tl = st.number_input(
                T("Lãi suất năm (%)"), min_value=0.0, max_value=100.0,
                value=5.4, step=0.1, key="tl_ls_moi"
            )
            thoi_diem_tl = st.selectbox(
                T("Thời điểm góp tiền"), ["Góp đầu tháng", "Góp cuối tháng"],
                format_func=T, key="tl_td_moi"
            )

        b1, b2 = st.columns(2)
        with b1:
            nut_tl_xt = st.button(T("Tính toán & Xem trước"), key="btn_tl_xt", use_container_width=True)
        with b2:
            nut_tl_luu = st.button(T("Lưu sổ tích lũy"), type="primary", key="btn_tl_luu", use_container_width=True)

        if nut_tl_xt or nut_tl_luu:
            if not ten_tl.strip():
                st.error(T("Vui lòng nhập tên sổ tiết kiệm."))
            elif von_dau_tl <= 0 and gop_thang_tl <= 0:
                st.error(T("Số tiền khởi điểm hoặc khoản góp hàng tháng phải lớn hơn 0."))
            else:
                kq_tl = tinh_tich_luy(
                    von_dau_tl, gop_thang_tl, ls_tl, ngay_tl, ky_tl,
                    thoi_diem_gop=thoi_diem_tl, ten_so=ten_tl.strip(),
                    ma_so=tao_id_moi() if nut_tl_luu else None
                )
                if nut_tl_luu:
                    st.session_state.danh_sach_tich_luy.append(kq_tl)
                    st.session_state.tl_xem_truoc = None
                    st.session_state.thong_bao_demo = "Đã lưu sổ tích lũy vào danh sách!"
                    st.rerun()
                else:
                    st.session_state.tl_xem_truoc = kq_tl
                    st.info(T("Đang xem trước (chưa lưu vào danh sách sổ)"))

        if ds_tl:
            st.divider()
            st.subheader(T("Chỉnh sửa sổ tích lũy"))
            map_tl = {s["id"]: f"{T(s['ten_so'])} ({dinh_dang_tien(s['gop_hang_thang'])}/{T('Tháng').lower()})" for s in ds_tl}
            id_tl_sua = st.selectbox(
                T("Chọn sổ cần chỉnh sửa"), list(map_tl.keys()),
                format_func=lambda i: map_tl[i], key="tl_id_sua"
            )
            tl_ht = next(s for s in ds_tl if s["id"] == id_tl_sua)
            ds_ky_tl = [3, 6, 9, 12, 18, 24, 36, 48, 60]
            ds_td = ["Góp đầu tháng", "Góp cuối tháng"]

            e1, e2 = st.columns(2, gap="large")
            with e1:
                ten_tl_s = st.text_input(T("Tên sổ tích lũy"), value=T(tl_ht["ten_so"]), key=f"sua_tl_ten_{id_tl_sua}")
                von_dau_s = nhap_tien(
                    "Số tiền khởi điểm", tl_ht["von_ban_dau"], f"sua_tl_vd_{id_tl_sua}",
                    cho_phep_0=True, chinh_xac=True
                )
                gop_s = nhap_tien(
                    "Số tiền góp mỗi tháng", tl_ht["gop_hang_thang"], f"sua_tl_gop_{id_tl_sua}",
                    cho_phep_0=True, chinh_xac=True
                )
            with e2:
                ngay_s = st.date_input(T("Ngày bắt đầu"), value=tl_ht["ngay_bat_dau"], key=f"sua_tl_ngay_{id_tl_sua}")
                idx_k = ds_ky_tl.index(tl_ht["so_thang"]) if tl_ht["so_thang"] in ds_ky_tl else 3
                ky_s = st.selectbox(
                    T("Kỳ hạn gửi"), ds_ky_tl, index=idx_k,
                    format_func=lambda x: T(f"{x} tháng"), key=f"sua_tl_ky_{id_tl_sua}"
                )
                ls_s = st.number_input(
                    T("Lãi suất năm (%)"), min_value=0.0, max_value=100.0,
                    value=float(tl_ht["lai_suat"]), step=0.1, key=f"sua_tl_ls_{id_tl_sua}"
                )
                td_s = st.selectbox(
                    T("Thời điểm góp tiền"), ds_td,
                    index=ds_td.index(tl_ht["thoi_diem_gop"]),
                    format_func=T, key=f"sua_tl_td_{id_tl_sua}"
                )

            bu1, bu2 = st.columns(2)
            with bu1:
                if st.button(T("Cập nhật sổ tích lũy"), type="primary", use_container_width=True, key="btn_upd_tl"):
                    if not ten_tl_s.strip():
                        st.error(T("Vui lòng nhập tên sổ tiết kiệm."))
                    elif von_dau_s <= 0 and gop_s <= 0:
                        st.error(T("Số tiền khởi điểm hoặc khoản góp hàng tháng phải lớn hơn 0."))
                    else:
                        tl_moi = tinh_tich_luy(
                            von_dau_s, gop_s, ls_s, ngay_s, ky_s,
                            thoi_diem_gop=td_s, ten_so=ten_tl_s.strip(), ma_so=id_tl_sua
                        )
                        st.session_state.danh_sach_tich_luy = [
                            tl_moi if s["id"] == id_tl_sua else s for s in ds_tl
                        ]
                        xoa_o_nhap_theo_tien_to(f"sua_tl_vd_{id_tl_sua}_")
                        xoa_o_nhap_theo_tien_to(f"sua_tl_gop_{id_tl_sua}_")
                        st.session_state.thong_bao_demo = "Đã cập nhật sổ tích lũy!"
                        st.rerun()
            with bu2:
                if st.button(T("Xóa sổ tích lũy này"), use_container_width=True, key="btn_del_tl_edit"):
                    st.session_state.danh_sach_tich_luy = [s for s in ds_tl if s["id"] != id_tl_sua]
                    st.session_state.thong_bao_demo = "Đã xóa sổ tiết kiệm."
                    st.rerun()

    with tab_tl_ct:
        kq_tl_ct = None
        if ds_tl:
            c_sel, c_del = st.columns([3.5, 1.2])
            with c_sel:
                map_tl_ct = {
                    s["id"]: f"{T(s['ten_so'])} ({dinh_dang_tien(s['tong_von_gop'])} · {s['lai_suat']:.2f}%)"
                    for s in ds_tl
                }
                id_tl_ct = st.selectbox(
                    T("Chọn sổ tích lũy để xem chi tiết"),
                    list(map_tl_ct.keys()),
                    format_func=lambda i: map_tl_ct[i],
                    key="tl_chon_ct"
                )
                kq_tl_ct = next(s for s in ds_tl if s["id"] == id_tl_ct)
            with c_del:
                st.write("")
                st.write("")
                if st.button(T("Xóa sổ tích lũy này"), use_container_width=True, key="btn_del_tl_ct"):
                    st.session_state.danh_sach_tich_luy = [s for s in ds_tl if s["id"] != id_tl_ct]
                    st.session_state.thong_bao_demo = "Đã xóa sổ tiết kiệm."
                    st.rerun()

        if st.session_state.tl_xem_truoc:
            kq_tl_ct = st.session_state.tl_xem_truoc
            cp1, cp2 = st.columns([3.5, 1.2])
            with cp1:
                st.info(T("Đang xem trước (chưa lưu vào danh sách sổ)"))
            with cp2:
                if st.button(f"✖ {T('Đóng chế độ xem trước')}", key="dong_tl_xt", use_container_width=True):
                    st.session_state.tl_xem_truoc = None
                    st.rerun()

        if kq_tl_ct:
            tt_tl, _ = xac_dinh_trang_thai_so(kq_tl_ct["ngay_dao_han"])
            st.markdown(
                f"### {T('Kết quả khoản tiết kiệm')} — {html.escape(T(kq_tl_ct['ten_so']))} "
                f"{badge_trang_thai(tt_tl)}",
                unsafe_allow_html=True
            )
            tong_ngay_tl = (kq_tl_ct["ngay_dao_han"] - kq_tl_ct["ngay_bat_dau"]).days
            suc_mua_tl = suc_mua_sau_lam_phat(kq_tl_ct["so_du_cuoi_ky"], tong_ngay_tl, LAM_PHAT_MAC_DINH)
            the_chi_so([
                ("Tổng vốn đã góp", dinh_dang_tien(kq_tl_ct["tong_von_gop"])),
                ("Tổng tiền lãi", dinh_dang_tien(kq_tl_ct["tong_lai"])),
                ("Tổng tiền nhận dự kiến", dinh_dang_tien(kq_tl_ct["so_du_cuoi_ky"])),
                ("Sức mua quy đổi hiện tại", dinh_dang_tien(suc_mua_tl)),
            ])
            st.caption(
                f"**{T('Ngày đáo hạn')}:** {kq_tl_ct['ngay_dao_han'].strftime('%d/%m/%Y')} · "
                f"**{T('Thời điểm góp tiền')}:** {T(kq_tl_ct['thoi_diem_gop'])} · "
                f"**{T('Sức mua quy đổi hiện tại')}** ({T('ước tính theo lạm phát')} {LAM_PHAT_MAC_DINH:.1f}%)"
            )

            with st.container(border=True):
                st.markdown(
                    f'<div class="chart-title">{T("Biểu đồ Vốn góp vs Tiền lãi tích lũy")} ({MA_TIEN})</div>',
                    unsafe_allow_html=True
                )
                cot_x = T("Mốc thời gian")
                st.area_chart(
                    {
                        cot_x: [moc_thoi_gian(d) for d, _, _ in kq_tl_ct["chuoi_thoi_gian"]],
                        T("Vốn góp lũy kế"): [quy_doi(v) for _, _, v in kq_tl_ct["chuoi_thoi_gian"]],
                        T("Lãi lũy kế"): [quy_doi(sd - v) for _, sd, v in kq_tl_ct["chuoi_thoi_gian"]],
                    },
                    x=cot_x,
                    y=[T("Vốn góp lũy kế"), T("Lãi lũy kế")],
                    color=[MAU_BIEU_DO, MAU_BIEU_DO_PHU],
                    height=265
                )

            st.subheader(T("Lịch gửi góp chi tiết"))
            bang_du_lieu(doi_bang(
                kq_tl_ct["bang_lich"],
                ["Số dư đầu kỳ", "Tiền góp", "Tiền lãi", "Số dư cuối kỳ"]
            ))
        else:
            st.info(T("Chưa có sổ tích lũy nào được lưu."))


# ============================================================
# 12. LỊCH ĐÁO HẠN (TÍCH HỢP CÓ KỲ HẠN & TÍCH LŨY)
# ============================================================

elif trang == "Lịch đáo hạn":

    st.title(T("Lịch đáo hạn"))
    st.caption(T("Theo dõi ngày đáo hạn và dòng tiền dự kiến của toàn bộ sổ tiết kiệm."))

    ds_gop = [
        {
            "loai": "Tiết kiệm có kỳ hạn",
            "ten_so": s["ten_so"],
            "so_thang": s["so_thang"],
            "ngay_bat_dau": s["ngay_bat_dau"],
            "ngay_dao_han": s["ngay_dao_han"],
            "tien_goc": s["tien_goc"],
            "tong_lai": s["tong_lai"],
            "tien_dao_han": s["tien_dao_han"],
        }
        for s in st.session_state.danh_sach_so
    ] + [
        {
            "loai": "Tiết kiệm tích lũy",
            "ten_so": s["ten_so"],
            "so_thang": s["so_thang"],
            "ngay_bat_dau": s["ngay_bat_dau"],
            "ngay_dao_han": s["ngay_dao_han"],
            "tien_goc": s["tong_von_gop"],
            "tong_lai": s["tong_lai"],
            "tien_dao_han": s["tien_dao_han"],
        }
        for s in st.session_state.danh_sach_tich_luy
    ]

    if not ds_gop:
        st.info(T("Chưa có sổ tiết kiệm nào được lưu."))
        st.button(
            T("Nạp dữ liệu mẫu"),
            key="demo_load_mat",
            type="primary",
            on_click=nap_du_lieu_mau
        )
    else:
        ds_sx = sorted(ds_gop, key=lambda s: s["ngay_dao_han"])
        sap_dh = [s for s in ds_sx if xac_dinh_trang_thai_so(s["ngay_dao_han"])[0] == "Sắp đáo hạn"]
        da_dh = [s for s in ds_sx if xac_dinh_trang_thai_so(s["ngay_dao_han"])[0] == "Đã đáo hạn"]

        the_chi_so([
            ("Sổ tiết kiệm mô phỏng", str(len(ds_sx))),
            ("Sắp đáo hạn", str(len(sap_dh))),
            ("Đã đáo hạn", str(len(da_dh))),
            ("Nhận khi đáo hạn", dinh_dang_tien(sum(s["tien_dao_han"] for s in ds_sx))),
        ])

        if sap_dh:
            ten_sap_dh = ", ".join(T(s["ten_so"]) for s in sap_dh)
            st.warning(f"**{T('Cảnh báo đáo hạn')}:** {T('Có sổ tiết kiệm sắp đáo hạn trong 30 ngày tới')} ({ten_sap_dh}).")

        bo_loc = st.selectbox(
            T("Lọc theo trạng thái"),
            ["Tất cả", "Sắp đáo hạn", "Đang hoạt động", "Đã đáo hạn"],
            format_func=T
        )

        bang_dh = []
        dong_tien_thang = {}
        for s in ds_sx:
            tt, con_lai = xac_dinh_trang_thai_so(s["ngay_dao_han"])
            if bo_loc != "Tất cả" and tt != bo_loc:
                continue
            thang_key = s["ngay_dao_han"].strftime("%Y-%m")
            dong_tien_thang[thang_key] = dong_tien_thang.get(thang_key, 0.0) + s["tien_dao_han"]
            bang_dh.append({
                "Loại sản phẩm": s["loai"],
                "Tên sổ tiết kiệm": T(s["ten_so"]),
                "Kỳ hạn": f"{s['so_thang']} tháng",
                "Ngày bắt đầu": s["ngay_bat_dau"].strftime("%d/%m/%Y"),
                "Ngày đáo hạn": s["ngay_dao_han"].strftime("%d/%m/%Y"),
                "Số ngày còn lại": T(f"{max(con_lai, 0)} ngày"),
                "Tiền gốc": dinh_dang_tien(s["tien_goc"]),
                "Tiền lãi": dinh_dang_tien(s["tong_lai"]),
                "Nhận khi đáo hạn": dinh_dang_tien(s["tien_dao_han"]),
                "Trạng thái": tt,
            })

        if bang_dh:
            bang_du_lieu(bang_dh)

            with st.container(border=True):
                st.markdown(
                    f'<div class="chart-title">{T("Dòng tiền đáo hạn theo tháng")} ({MA_TIEN})</div>',
                    unsafe_allow_html=True
                )
                cac_thang = sorted(dong_tien_thang.keys())
                cot_x = T("Tháng đáo hạn")
                cot_y = f"{T('Nhận khi đáo hạn')} ({MA_TIEN})"
                st.bar_chart(
                    {cot_x: cac_thang, cot_y: [quy_doi(dong_tien_thang[m]) for m in cac_thang]},
                    x=cot_x,
                    y=cot_y,
                    color=MAU_BIEU_DO,
                    height=260
                )
        else:
            st.info(T("Không có sổ nào phù hợp bộ lọc."))


# ============================================================
# 13. SO SÁNH TIẾT KIỆM (4 TABS: SẢN PHẨM, LÃI KÉP, LẠM PHÁT, CD LADDER)
# ============================================================

elif trang == "So sánh tiết kiệm":

    st.title(T("So sánh tiết kiệm"))

    tab_sp, tab_lk, tab_lp, tab_cd = st.tabs([
        T("Có kỳ hạn vs Không kỳ hạn"),
        T("Lãi đơn vs Lãi kép"),
        T("Lạm phát & Lãi suất thực"),
        T("Bậc thang kỳ hạn (CD Ladder)"),
    ])

    with tab_sp:
        a, b = st.columns(2, gap="large")
        with a:
            tien_goc = nhap_tien(
                "Số tiền đầu tư", 100_000_000, "ss_goc",
                muc_nhanh=[50_000_000, 100_000_000, 200_000_000, 500_000_000]
            )
            so_thang = st.selectbox(
                T("Thời gian gửi"), [3, 6, 9, 12, 18, 24, 36],
                index=3, format_func=lambda x: T(f"{x} tháng")
            )
        with b:
            lai_ckh = st.number_input(T("Lãi suất có kỳ hạn (%/năm)"), min_value=0.0, max_value=100.0, value=5.5, step=0.1)
            lai_kkh = st.number_input(T("Lãi suất không kỳ hạn (%/năm)"), min_value=0.0, max_value=100.0, value=0.5, step=0.1)

        if st.button(T("So sánh hai sản phẩm"), type="primary"):
            if tien_goc <= 0:
                st.error(T("Số tiền gửi phải lớn hơn 0."))
            else:
                st.session_state.ket_qua_so_sanh = {
                    "goc": tien_goc,
                    "ckh": tinh_co_ky_han(tien_goc, lai_ckh, date.today(), so_thang, "Nhận lãi cuối kỳ", "Hàng tháng"),
                    "kkh": tinh_khong_ky_han(tien_goc, lai_kkh, date.today(), so_thang, [], [])
                }

        ss = st.session_state.ket_qua_so_sanh
        if ss:
            bang_du_lieu([
                {
                    "Sản phẩm": ten,
                    "Tiền gốc": dinh_dang_tien(ss["goc"]),
                    "Tiền lãi": dinh_dang_tien(kq["tong_lai"]),
                    "Tổng giá trị": dinh_dang_tien(kq[khoa]),
                }
                for ten, kq, khoa in [
                    ("Tiết kiệm có kỳ hạn", ss["ckh"], "tong_nhan"),
                    ("Tiết kiệm không kỳ hạn", ss["kkh"], "so_du"),
                ]
            ])

            chenh = ss["ckh"]["tong_nhan"] - ss["kkh"]["so_du"]
            if chenh > 0:
                st.success(f"{T('Gửi có kỳ hạn cao hơn')} {dinh_dang_tien(chenh)}.")
            elif chenh < 0:
                st.info(f"{T('Gửi không kỳ hạn cao hơn')} {dinh_dang_tien(-chenh)}.")
            else:
                st.info(T("Hai phương án có giá trị tương đương."))

            c1, c2 = st.columns(2, gap="medium")
            with c1:
                with st.container(border=True):
                    st.markdown(
                        f'<div class="chart-title">{T("Biểu đồ so sánh tổng giá trị nhận được")} ({MA_TIEN})</div>',
                        unsafe_allow_html=True
                    )
                    st.bar_chart(
                        {
                            T("Sản phẩm"): [T("Tiết kiệm có kỳ hạn"), T("Tiết kiệm không kỳ hạn")],
                            T("Tiền gốc"): [quy_doi(ss["goc"]), quy_doi(ss["goc"])],
                            T("Tiền lãi"): [quy_doi(ss["ckh"]["tong_lai"]), quy_doi(ss["kkh"]["tong_lai"])],
                        },
                        x=T("Sản phẩm"),
                        y=[T("Tiền gốc"), T("Tiền lãi")],
                        color=[MAU_BIEU_DO, MAU_BIEU_DO_PHU],
                        height=250
                    )
            with c2:
                with st.container(border=True):
                    st.markdown(
                        f'<div class="chart-title">{T("Tiền lãi")} ({MA_TIEN})</div>',
                        unsafe_allow_html=True
                    )
                    st.bar_chart(
                        {
                            T("Sản phẩm"): [T("Tiết kiệm có kỳ hạn"), T("Tiết kiệm không kỳ hạn")],
                            T("Tiền lãi"): [quy_doi(ss["ckh"]["tong_lai"]), quy_doi(ss["kkh"]["tong_lai"])],
                        },
                        x=T("Sản phẩm"),
                        y=T("Tiền lãi"),
                        color=MAU_BIEU_DO,
                        height=250
                    )

    with tab_lk:
        st.subheader(T("So sánh lãi đơn và lãi kép"))
        a, b = st.columns(2, gap="large")
        with a:
            goc = nhap_tien(
                "Số tiền gốc", 100_000_000, "ss_lai_goc",
                muc_nhanh=[50_000_000, 100_000_000, 200_000_000, 500_000_000]
            )
            lai_nam = st.number_input(T("Lãi suất năm (%)"), min_value=0.0, max_value=100.0, value=6.0, step=0.1, key="ss_lk_ls")
        with b:
            so_nam = st.number_input(T("Thời gian đầu tư (năm)"), min_value=0.5, max_value=100.0, value=5.0, step=0.5, key="ss_lk_nam")
            tan_suat = st.selectbox(
                T("Tần suất nhập lãi"), [12, 4, 2, 1],
                format_func=lambda x: T({12: "Hàng tháng", 4: "Hàng quý", 2: "6 tháng một lần", 1: "Hàng năm"}[x]),
                key="ss_lk_ts"
            )

        lai_don = goc * (lai_nam / 100.0) * so_nam
        lai_kep = goc * (1.0 + (lai_nam / 100.0) / tan_suat) ** (tan_suat * so_nam) - goc
        the_chi_so([
            ("Tiền lãi đơn", dinh_dang_tien(lai_don)),
            ("Tiền lãi kép", dinh_dang_tien(lai_kep)),
            ("Chênh lệch", dinh_dang_tien(lai_kep - lai_don)),
        ])

        if goc > 0:
            so_buoc = max(4, int(round(so_nam * 2)))
            moc_nam = [round(so_nam * i / so_buoc, 2) for i in range(so_buoc + 1)]
            ds_don = [quy_doi(goc + goc * (lai_nam / 100.0) * t) for t in moc_nam]
            ds_kep = [quy_doi(goc * (1.0 + (lai_nam / 100.0) / tan_suat) ** (tan_suat * t)) for t in moc_nam]

            with st.container(border=True):
                st.markdown(
                    f'<div class="chart-title">{T("Tăng trưởng Lãi đơn vs Lãi kép theo thời gian")} ({MA_TIEN})</div>',
                    unsafe_allow_html=True
                )
                cot_x = T("Năm")
                st.line_chart(
                    {
                        cot_x: moc_nam,
                        T("Lãi đơn"): ds_don,
                        T("Lãi kép"): ds_kep,
                    },
                    x=cot_x,
                    y=[T("Lãi đơn"), T("Lãi kép")],
                    color=[MAU_BIEU_DO_PHU, MAU_BIEU_DO],
                    height=270
                )

    with tab_lp:
        st.subheader(T("Lạm phát & Lãi suất thực"))
        a, b = st.columns(2, gap="large")
        with a:
            goc_lp = nhap_tien(
                "Số tiền gốc", 100_000_000, "lp_goc",
                muc_nhanh=[50_000_000, 100_000_000, 200_000_000, 500_000_000]
            )
            ls_dn = st.number_input(
                T("Lãi suất danh nghĩa (%/năm)"), min_value=0.0, max_value=100.0,
                value=5.5, step=0.1, key="lp_ls_dn"
            )
        with b:
            ty_le_lp = st.number_input(
                T("Tỷ lệ lạm phát dự kiến (%/năm)"), min_value=0.0, max_value=50.0,
                value=LAM_PHAT_MAC_DINH, step=0.1, key="lp_ty_le"
            )
            so_nam_lp = st.number_input(
                T("Thời gian đầu tư (năm)"), min_value=0.5, max_value=50.0,
                value=5.0, step=0.5, key="lp_nam"
            )
            ts_lp = st.selectbox(
                T("Tần suất nhập lãi"), [12, 4, 2, 1],
                format_func=lambda x: T({12: "Hàng tháng", 4: "Hàng quý", 2: "6 tháng một lần", 1: "Hàng năm"}[x]),
                key="lp_ts"
            )

        if goc_lp > 0:
            kq_lp = tinh_lam_phat(goc_lp, ls_dn, ty_le_lp, so_nam_lp, ts_lp)
            la_duong = kq_lp["lai_suat_thuc"] >= 0
            st.markdown(
                badge_trang_thai("Lãi suất thực dương" if la_duong else "Lãi suất thực âm"),
                unsafe_allow_html=True
            )
            st.write("")
            the_chi_so([
                ("Lãi suất thực (Fisher)", f"{kq_lp['lai_suat_thuc']:+.2f}%"),
                ("Giá trị danh nghĩa", dinh_dang_tien(kq_lp["gia_tri_danh_nghia"])),
                ("Sức mua thực tế (quy đổi hiện tại)", dinh_dang_tien(kq_lp["suc_mua_thuc"])),
                ("Giá trị bị lạm phát bào mòn", dinh_dang_tien(kq_lp["hao_hut_lam_phat"])),
            ])
            if la_duong:
                st.success(
                    f"**{T('Lãi thực nhận sau lạm phát')}:** +{dinh_dang_tien(kq_lp['lai_thuc'])}. "
                    f"{T('Giải thích lãi suất thực dương')}"
                )
            else:
                st.warning(
                    f"**{T('Lãi thực nhận sau lạm phát')}:** −{dinh_dang_tien(abs(kq_lp['lai_thuc']))}. "
                    f"{T('Cảnh báo lãi suất thực âm')}"
                )

            with st.container(border=True):
                st.markdown(
                    f'<div class="chart-title">{T("Biểu đồ Giá trị danh nghĩa vs Sức mua thực tế")} ({MA_TIEN})</div>',
                    unsafe_allow_html=True
                )
                cot_x = T("Năm")
                st.line_chart(
                    {
                        cot_x: kq_lp["moc_nam"],
                        T("Giá trị danh nghĩa"): [quy_doi(v) for v in kq_lp["ds_danh_nghia"]],
                        T("Sức mua thực tế (quy đổi hiện tại)"): [quy_doi(v) for v in kq_lp["ds_thuc"]],
                    },
                    x=cot_x,
                    y=[T("Giá trị danh nghĩa"), T("Sức mua thực tế (quy đổi hiện tại)")],
                    color=[MAU_BIEU_DO_PHU, MAU_BIEU_DO],
                    height=270
                )

    with tab_cd:
        st.subheader(T("Bậc thang kỳ hạn (CD Ladder)"))
        st.info(T("Giải thích bậc thang kỳ hạn"))

        c1, c2 = st.columns(2, gap="large")
        with c1:
            von_cd = nhap_tien(
                "Tổng vốn phân bổ", 300_000_000, "cd_von",
                muc_nhanh=[100_000_000, 200_000_000, 300_000_000, 500_000_000]
            )
            ngay_cd = st.date_input(T("Ngày gửi tiền"), value=date.today(), key="cd_ngay")
        with c2:
            ds_ky_cd = st.multiselect(
                T("Chọn các kỳ hạn trong bậc thang (tối thiểu 2)"),
                list(LAI_SUAT_MAU.keys()),
                default=[3, 6, 12, 18],
                format_func=lambda x: f"{T(f'{x} tháng')} ({LAI_SUAT_MAU[x]:.1f}%)",
                key="cd_ky_han"
            )
            cach_cd = st.selectbox(
                T("Hình thức nhận lãi"),
                ["Nhận lãi cuối kỳ", "Nhận lãi hàng tháng", "Tái tục cả gốc và lãi"],
                format_func=T, key="cd_cach"
            )

        if len(ds_ky_cd) < 2:
            st.warning(T("Vui lòng chọn ít nhất 2 kỳ hạn để tạo bậc thang."))
        elif von_cd > 0:
            kq_cd = tinh_bac_thang_ky_han(von_cd, ngay_cd, ds_ky_cd, cach_cd)
            the_chi_so([
                ("Số bậc kỳ hạn", str(kq_cd["so_bac"])),
                ("Lãi suất TB gia quyền", f"{kq_cd['lai_suat_tb']:.2f}%"),
                ("Chênh lệch lãi suất so với kỳ hạn ngắn nhất", f"+{kq_cd['chenh_lai_suat']:.2f}%"),
                ("Tổng tiền lãi", dinh_dang_tien(kq_cd["tong_lai"])),
            ])

            st.subheader(T("Phân bổ chi tiết từng bậc"))
            bang_du_lieu([
                {
                    "Bậc": f"#{i}",
                    "Kỳ hạn": f"{s['so_thang']} tháng",
                    "Lãi suất năm": f"{s['lai_suat']:.2f}%",
                    "Tiền gốc": dinh_dang_tien(s["tien_goc"]),
                    "Ngày đáo hạn": s["ngay_dao_han"].strftime("%d/%m/%Y"),
                    "Tiền lãi": dinh_dang_tien(s["tong_lai"]),
                    "Nhận khi đáo hạn": dinh_dang_tien(s["tien_dao_han"]),
                }
                for i, s in enumerate(kq_cd["cac_so"], 1)
            ])

            with st.container(border=True):
                st.markdown(
                    f'<div class="chart-title">{T("Dòng tiền đáo hạn theo tháng")} ({MA_TIEN})</div>',
                    unsafe_allow_html=True
                )
                cot_x = T("Tháng đáo hạn")
                cot_y = f"{T('Nhận khi đáo hạn')} ({MA_TIEN})"
                st.bar_chart(
                    {
                        cot_x: [s["ngay_dao_han"].strftime("%Y-%m") for s in kq_cd["cac_so"]],
                        cot_y: [quy_doi(s["tien_dao_han"]) for s in kq_cd["cac_so"]],
                    },
                    x=cot_x,
                    y=cot_y,
                    color=MAU_BIEU_DO,
                    height=240
                )

            if st.button(T("Tạo toàn bộ sổ bậc thang vào danh mục"), type="primary", use_container_width=True):
                for s in kq_cd["cac_so"]:
                    so_luu = dict(s)
                    so_luu["id"] = tao_id_moi()
                    st.session_state.danh_sach_so.append(so_luu)
                st.session_state.thong_bao_demo = "Đã tạo toàn bộ sổ bậc thang vào danh sách sổ có kỳ hạn!"
                st.rerun()


# ============================================================
# 14. MỤC TIÊU TIẾT KIỆM (TABS, NẠP THÊM NHANH, CHỈNH SỬA TRỰC TIẾP)
# ============================================================

elif trang == "Mục tiêu tiết kiệm":

    st.title(T("Mục tiêu tiết kiệm"))

    ds_mt = st.session_state.danh_sach_muc_tieu
    tab_mt_tq, tab_mt_them, tab_mt_ct = st.tabs([
        T("Tổng quan mục tiêu"),
        T("Thêm & Chỉnh sửa mục tiêu"),
        T("Kế hoạch chi tiết"),
    ])

    with tab_mt_tq:
        if not ds_mt:
            st.info(T("Chưa có mục tiêu tiết kiệm nào."))
        else:
            for i in range(0, len(ds_mt), 2):
                cols = st.columns(2, gap="medium")
                for cot, mt in zip(cols, ds_mt[i:i + 2]):
                    with cot:
                        with st.container(border=True):
                            tt_mt = "Đã đạt mục tiêu" if mt["hien_tai"] >= mt["muc_tieu"] else "Đang tích lũy"
                            st.markdown(
                                f'<div class="goal-header">'
                                f'<span class="goal-name">{html.escape(T(mt["ten"]))}</span>'
                                f'{badge_trang_thai(tt_mt)}'
                                f'</div>',
                                unsafe_allow_html=True
                            )
                            st.progress(min(mt["phan_tram"] / 100.0, 1.0))
                            st.caption(
                                f"**{T('Hoàn thành')}:** {mt['phan_tram']:.1f}% · "
                                f"**{T('Số tiền đang có')}:** {dinh_dang_tien(mt['hien_tai'])} / {dinh_dang_tien(mt['muc_tieu'])}  \n"
                                f"**{T('Số tiền còn thiếu')}:** {dinh_dang_tien(mt['con_thieu'])} · "
                                f"**{T('Thời gian dự kiến')}:** {T(str(mt['so_thang']) + ' tháng') if mt['dat_muc_tieu'] else '—'}"
                            )

            st.divider()
            st.subheader(T("Nạp thêm nhanh vào mục tiêu"))
            c_m1, c_m2 = st.columns([1.2, 1.5], gap="large")
            with c_m1:
                map_nap = {m["id"]: f"{T(m['ten'])} ({m['phan_tram']:.1f}%)" for m in ds_mt}
                id_nap = st.selectbox(
                    T("Chọn mục tiêu"), list(map_nap.keys()),
                    format_func=lambda k: map_nap[k], key="mt_id_nap"
                )
            with c_m2:
                tien_nap = nhap_tien(
                    "Số tiền nạp thêm", 5_000_000, "mt_nap_them",
                    muc_nhanh=[1_000_000, 5_000_000, 10_000_000, 20_000_000]
                )
            if st.button(T("+ Nạp thêm vào mục tiêu"), type="primary"):
                if tien_nap <= 0:
                    st.error(T("Số tiền giao dịch phải lớn hơn 0."))
                else:
                    ds_moi = []
                    for m in ds_mt:
                        if m["id"] == id_nap:
                            m_moi = tinh_muc_tieu(
                                m["muc_tieu"], m["hien_tai"] + tien_nap,
                                m["hang_thang"], m["lai_suat"],
                                m.get("thoi_diem_gop", "Góp cuối tháng")
                            )
                            m_moi.update({"id": m["id"], "ten": m["ten"]})
                            ds_moi.append(m_moi)
                        else:
                            ds_moi.append(m)
                    st.session_state.danh_sach_muc_tieu = ds_moi
                    xoa_o_nhap_theo_tien_to(f"sua_mt_ht_{id_nap}_")
                    st.session_state.thong_bao_demo = "Đã nạp thêm vào mục tiêu!"
                    st.rerun()

    with tab_mt_them:
        st.subheader(T("Thêm mục tiêu tiết kiệm mới"))
        ten_mt = st.text_input(
            T("Tên mục tiêu"),
            value=T("Quỹ dự phòng khẩn cấp"),
            placeholder=T("Ví dụ: Quỹ mua xe, Du lịch"),
            key=f"mt_ten_{st.session_state.ngon_ngu}"
        )
        a, b = st.columns(2, gap="large")
        with a:
            muc_tieu = nhap_tien(
                "Số tiền mục tiêu", 200_000_000, "mt_tien",
                muc_nhanh=[50_000_000, 100_000_000, 200_000_000, 500_000_000]
            )
            hien_tai = nhap_tien(
                "Số tiền đang có", 50_000_000, "mt_hien_tai", cho_phep_0=True,
                muc_nhanh=[10_000_000, 50_000_000, 100_000_000]
            )
        with b:
            hang_thang = nhap_tien(
                "Tiết kiệm mỗi tháng", 5_000_000, "mt_thang", cho_phep_0=True,
                muc_nhanh=[2_000_000, 5_000_000, 10_000_000, 20_000_000]
            )
            lai_suat = st.number_input(
                T("Lợi suất kỳ vọng (%/năm)"), min_value=0.0, max_value=100.0, value=5.0, step=0.1,
                key="mt_ls_moi"
            )
            thoi_diem = st.selectbox(
                T("Thời điểm góp tiền"), ["Góp cuối tháng", "Góp đầu tháng"],
                format_func=T, key="mt_thoi_diem"
            )
        st.caption(T("Giả định mục tiêu"))

        if st.button(T("Lưu mục tiêu tiết kiệm"), type="primary"):
            if not ten_mt.strip():
                st.error(T("Vui lòng nhập tên mục tiêu."))
            elif muc_tieu <= 0:
                st.error(T("Mục tiêu phải lớn hơn 0."))
            else:
                kq_mt = tinh_muc_tieu(muc_tieu, hien_tai, hang_thang, lai_suat, thoi_diem)
                kq_mt.update({"id": tao_id_moi(), "ten": ten_mt.strip()})
                st.session_state.danh_sach_muc_tieu.append(kq_mt)
                st.session_state.thong_bao_demo = "Đã thêm mục tiêu tiết kiệm!"
                st.rerun()

        if ds_mt:
            st.divider()
            st.subheader(T("Chỉnh sửa mục tiêu đang có"))
            map_mt_s = {m["id"]: f"{T(m['ten'])} ({m['phan_tram']:.1f}%)" for m in ds_mt}
            id_mt_s = st.selectbox(
                T("Chọn mục tiêu"), list(map_mt_s.keys()),
                format_func=lambda k: map_mt_s[k], key="mt_id_sua"
            )
            mt_ht = next(m for m in ds_mt if m["id"] == id_mt_s)
            ds_td_mt = ["Góp cuối tháng", "Góp đầu tháng"]

            ten_mt_s = st.text_input(T("Tên mục tiêu"), value=T(mt_ht["ten"]), key=f"sua_mt_ten_{id_mt_s}")
            e1, e2 = st.columns(2, gap="large")
            with e1:
                mt_s = nhap_tien("Số tiền mục tiêu", mt_ht["muc_tieu"], f"sua_mt_tg_{id_mt_s}", chinh_xac=True)
                ht_s = nhap_tien("Số tiền đang có", mt_ht["hien_tai"], f"sua_mt_ht_{id_mt_s}", cho_phep_0=True, chinh_xac=True)
            with e2:
                th_s = nhap_tien("Tiết kiệm mỗi tháng", mt_ht["hang_thang"], f"sua_mt_th_{id_mt_s}", cho_phep_0=True, chinh_xac=True)
                ls_s = st.number_input(
                    T("Lợi suất kỳ vọng (%/năm)"), min_value=0.0, max_value=100.0,
                    value=float(mt_ht["lai_suat"]), step=0.1, key=f"sua_mt_ls_{id_mt_s}"
                )
                td_ht = mt_ht.get("thoi_diem_gop", "Góp cuối tháng")
                td_s = st.selectbox(
                    T("Thời điểm góp tiền"), ds_td_mt,
                    index=ds_td_mt.index(td_ht) if td_ht in ds_td_mt else 0,
                    format_func=T, key=f"sua_mt_td_{id_mt_s}"
                )

            bu1, bu2 = st.columns(2)
            with bu1:
                if st.button(T("Cập nhật mục tiêu"), type="primary", use_container_width=True, key="btn_upd_mt"):
                    if not ten_mt_s.strip():
                        st.error(T("Vui lòng nhập tên mục tiêu."))
                    elif mt_s <= 0:
                        st.error(T("Mục tiêu phải lớn hơn 0."))
                    else:
                        mt_moi = tinh_muc_tieu(mt_s, ht_s, th_s, ls_s, td_s)
                        mt_moi.update({"id": id_mt_s, "ten": ten_mt_s.strip()})
                        st.session_state.danh_sach_muc_tieu = [
                            mt_moi if m["id"] == id_mt_s else m for m in ds_mt
                        ]
                        xoa_o_nhap_theo_tien_to(f"sua_mt_tg_{id_mt_s}_")
                        xoa_o_nhap_theo_tien_to(f"sua_mt_ht_{id_mt_s}_")
                        xoa_o_nhap_theo_tien_to(f"sua_mt_th_{id_mt_s}_")
                        st.session_state.thong_bao_demo = "Đã cập nhật mục tiêu tiết kiệm!"
                        st.rerun()
            with bu2:
                if st.button(T("Xóa mục tiêu này"), use_container_width=True, key="btn_del_mt_edit"):
                    st.session_state.danh_sach_muc_tieu = [m for m in ds_mt if m["id"] != id_mt_s]
                    st.rerun()

    with tab_mt_ct:
        if not ds_mt:
            st.info(T("Chưa có mục tiêu tiết kiệm nào."))
        else:
            c_sel, c_del = st.columns([3.5, 1.2])
            with c_sel:
                map_mt = {m["id"]: f"{T(m['ten'])} ({m['phan_tram']:.1f}%)" for m in ds_mt}
                id_mt = st.selectbox(
                    T("Chọn mục tiêu để xem kế hoạch chi tiết"),
                    list(map_mt.keys()),
                    format_func=lambda k: map_mt[k],
                    key="mt_chon_xem"
                )
                kq = next(m for m in ds_mt if m["id"] == id_mt)
            with c_del:
                st.write("")
                st.write("")
                if st.button(T("Xóa mục tiêu này"), use_container_width=True, key="btn_del_mt_ct"):
                    st.session_state.danh_sach_muc_tieu = [m for m in ds_mt if m["id"] != id_mt]
                    st.rerun()

            if kq["hien_tai"] >= kq["muc_tieu"]:
                st.success(T("Bạn đã đạt mục tiêu tiết kiệm!"))
            elif kq["dat_muc_tieu"]:
                st.success(f"{T('Dự kiến đạt mục tiêu sau')} {T(str(kq['so_thang']) + ' tháng')}.")
            else:
                st.warning(T("Chưa thể đạt mục tiêu với kế hoạch này."))

            suc_mua_mt = suc_mua_sau_lam_phat(
                kq["so_du"], kq["so_thang"] * 30.4375, LAM_PHAT_MAC_DINH
            )
            st.caption(
                f"**{T('Thời điểm góp tiền')}:** {T(kq.get('thoi_diem_gop', 'Góp cuối tháng'))} · "
                f"**{T('Lợi suất kỳ vọng (%/năm)')}:** {kq['lai_suat']:.2f}% · "
                f"**{T('Sức mua quy đổi hiện tại')}:** {dinh_dang_tien(suc_mua_mt)} "
                f"({T('ước tính theo lạm phát')} {LAM_PHAT_MAC_DINH:.1f}%)"
            )
            the_chi_so([
                ("Mục tiêu", dinh_dang_tien(kq["muc_tieu"])),
                ("Số tiền còn thiếu", dinh_dang_tien(kq["con_thieu"])),
                ("Hoàn thành", f"{kq['phan_tram']:.1f}%"),
                ("Thời gian dự kiến", T(f"{kq['so_thang']} tháng") if kq["dat_muc_tieu"] else "—"),
            ])

            with st.container(border=True):
                st.markdown(
                    f'<div class="chart-title">{T("Dự kiến tích lũy")} ({MA_TIEN})</div>',
                    unsafe_allow_html=True
                )
                cot_x = T("Tháng")
                cot_y = f"{T('Tổng số dư')} ({MA_TIEN})"
                st.line_chart(
                    {
                        cot_x: list(range(len(kq["bieu_do"]))),
                        cot_y: [quy_doi(v) for v in kq["bieu_do"]],
                    },
                    x=cot_x,
                    y=cot_y,
                    color=MAU_BIEU_DO,
                    height=260
                )

            st.subheader(T("Kế hoạch từng tháng"))
            bang_du_lieu(doi_bang(kq["lich"], ["Tiền góp", "Tiền lãi", "Tổng số dư"]))


# ============================================================
# 15. QUY ĐỔI NGOẠI TỆ (RÕ ĐƠN VỊ & TỶ GIÁ THAM KHẢO)
# ============================================================

elif trang == "Quy đổi ngoại tệ":

    st.title(T("Quy đổi ngoại tệ"))
    st.warning(T("Công cụ quy đổi ngoại tệ mô phỏng"))
    st.info(T("Dùng tỷ giá mẫu tham khảo hoặc tỷ giá bạn đã sửa ở thanh bên."))

    bang_ty_gia = st.session_state.ty_gia

    a, b, c = st.columns(3)
    with a:
        chuoi = st.text_input(T("Số tiền"), value="100")
    with b:
        tu = st.selectbox(T("Từ"), list(NGOAI_TE), index=1, format_func=lambda m: f"{m} - {T(NGOAI_TE[m]['ten'])}")
    with c:
        sang = st.selectbox(T("Sang"), list(NGOAI_TE), index=0, format_func=lambda m: f"{m} - {T(NGOAI_TE[m]['ten'])}")

    so = phan_tich_so(chuoi)
    if so is None or so < 0:
        st.error(T("Vui lòng nhập số tiền hợp lệ lớn hơn 0 (chỉ dùng chữ số và dấu . hoặc ,)."))
    else:
        ty_gia_cap = bang_ty_gia[tu] / bang_ty_gia[sang]
        ket_qua = so * ty_gia_cap
        m1, m2 = st.columns(2)
        with m1:
            st.metric(
                f"{viet_so(so, NGOAI_TE[tu]['le'])} {tu} {T('bằng')}",
                f"{viet_so(ket_qua, NGOAI_TE[sang]['le'])} {sang} ({NGOAI_TE[sang]['ky_hieu']})"
            )
        with m2:
            st.metric(
                T("Tỷ giá quy đổi"),
                f"1 {tu} = {viet_so(ty_gia_cap, 4 if ty_gia_cap < 1 else 2)} {sang}"
            )

    st.subheader(T("Bảng tỷ giá đang dùng"))
    bang_du_lieu([{
        "Mã": m,
        "Tên": T(NGOAI_TE[m]["ten"]),
        "VND cho 1 đơn vị": viet_so(bang_ty_gia[m], 2)
    } for m in NGOAI_TE if m != "VND"])


# ============================================================
# 16. BÁO CÁO TÀI CHÍNH (TABS GỌN GÀNG + XUẤT CSV ĐẦY ĐỦ)
# ============================================================

elif trang == "Báo cáo tài chính":

    st.title(T("Báo cáo tài chính"))

    if st.session_state.kkh_can_tinh_lai:
        st.warning(
            f"**{T('Tiết kiệm không kỳ hạn')}:** "
            f"{T('Thông số đã thay đổi. Vui lòng tính toán lại để cập nhật kết quả.')}"
        )

    ds_so = st.session_state.danh_sach_so
    ds_tl = st.session_state.danh_sach_tich_luy
    kkh = None if st.session_state.kkh_can_tinh_lai else st.session_state.ket_qua_khong_ky_han
    ds_mt = st.session_state.danh_sach_muc_tieu
    th = tong_hop_danh_muc(ds_so, kkh, ds_mt, ds_tl)

    tab_bc_th, tab_bc_gd, tab_bc_ls = st.tabs([
        T("Tổng hợp danh mục"),
        T("Lịch sử giao dịch"),
        T("Lịch sử thay đổi lãi suất"),
    ])

    with tab_bc_th:
        bao_cao = []
        for s in ds_so:
            tt, _ = xac_dinh_trang_thai_so(s["ngay_dao_han"])
            bao_cao.append({
                "Sản phẩm": f"{T('Tiết kiệm có kỳ hạn')} — {T(s['ten_so'])}",
                "Tiền gốc": s["tien_goc"],
                "Tiền lãi": s["tong_lai"],
                "Số dư còn trong sổ": s["so_du_trong_so"],
                "Lãi đã nhận định kỳ": s["lai_da_nhan_ngoai"],
                "Tổng giá trị": s["tong_nhan"],
                "Ngày bắt đầu": s["ngay_bat_dau"].isoformat(),
                "Ngày kết thúc": s["ngay_dao_han"].isoformat(),
                "Trạng thái": tt,
            })

        for s in ds_tl:
            tt, _ = xac_dinh_trang_thai_so(s["ngay_dao_han"])
            bao_cao.append({
                "Sản phẩm": f"{T('Tiết kiệm tích lũy')} — {T(s['ten_so'])}",
                "Tiền gốc": s["tong_von_gop"],
                "Tiền lãi": s["tong_lai"],
                "Số dư còn trong sổ": s["so_du_cuoi_ky"],
                "Lãi đã nhận định kỳ": 0.0,
                "Tổng giá trị": s["so_du_cuoi_ky"],
                "Ngày bắt đầu": s["ngay_bat_dau"].isoformat(),
                "Ngày kết thúc": s["ngay_dao_han"].isoformat(),
                "Trạng thái": tt,
            })

        if kkh:
            bao_cao.append({
                "Sản phẩm": T("Tiết kiệm không kỳ hạn"),
                "Tiền gốc": kkh["von_goc_rong"],
                "Tiền lãi": kkh["tong_lai"],
                "Số dư còn trong sổ": kkh["so_du"],
                "Lãi đã nhận định kỳ": 0.0,
                "Tổng giá trị": kkh["so_du"],
                "Ngày bắt đầu": kkh["ngay_bat_dau"].isoformat(),
                "Ngày kết thúc": (kkh["ngay_ket_thuc"] - timedelta(days=1)).isoformat(),
                "Trạng thái": "Đang hoạt động",
            })

        if bao_cao:
            the_chi_so([
                ("Tổng tiền gốc", dinh_dang_tien(th["tong_goc"])),
                ("Tổng tiền lãi", dinh_dang_tien(th["tong_lai"])),
                ("Số dư dự kiến", dinh_dang_tien(th["tong_so_du_trong_so"])),
                ("Lãi đã nhận định kỳ", dinh_dang_tien(th["lai_da_nhan_ngoai"])),
            ])

            c_b1, c_b2 = st.columns(2, gap="medium")
            with c_b1:
                with st.container(border=True):
                    st.markdown(
                        f'<div class="chart-title">{T("So sánh các hình thức tiết kiệm")} ({MA_TIEN})</div>',
                        unsafe_allow_html=True
                    )
                    st.bar_chart(
                        {
                            T("Sản phẩm"): [
                                T("Tiết kiệm có kỳ hạn"),
                                T("Tiết kiệm tích lũy"),
                                T("Tiết kiệm không kỳ hạn"),
                            ],
                            T("Tiền gốc"): [
                                quy_doi(th["goc_ckh"]),
                                quy_doi(th["goc_tl"]),
                                quy_doi(th["goc_kkh"]),
                            ],
                            T("Tiền lãi"): [
                                quy_doi(th["lai_ckh"]),
                                quy_doi(th["lai_tl"]),
                                quy_doi(th["lai_kkh"]),
                            ],
                        },
                        x=T("Sản phẩm"),
                        y=[T("Tiền gốc"), T("Tiền lãi")],
                        color=[MAU_BIEU_DO, MAU_BIEU_DO_PHU],
                        height=260
                    )

            with c_b2:
                with st.container(border=True):
                    st.markdown(
                        f'<div class="chart-title">{T("Biểu đồ tăng trưởng tài sản")} ({MA_TIEN})</div>',
                        unsafe_allow_html=True
                    )
                    moc_ngay, gia_tri_moc = tong_hop_dong_thoi_gian(ds_so, kkh, ds_tl)
                    cot_x = T("Mốc thời gian")
                    cot_y = f"{T('Số dư dự kiến')} ({MA_TIEN})"
                    st.area_chart(
                        {cot_x: moc_ngay, cot_y: gia_tri_moc},
                        x=cot_x,
                        y=cot_y,
                        color=MAU_BIEU_DO,
                        height=260
                    )

            st.subheader(T("Tổng hợp theo sản phẩm & sổ tiết kiệm"))
            bang = doi_bang(bao_cao, [
                "Tiền gốc", "Tiền lãi", "Số dư còn trong sổ", "Lãi đã nhận định kỳ", "Tổng giá trị"
            ])
            bang_du_lieu(bang)
            tai_csv(T("Tải báo cáo tổng hợp (CSV)"), bang, f"savora_bao_cao_{MA_TIEN}.csv")
        else:
            st.info(T("Chưa có kết quả mô phỏng để tạo báo cáo."))

    with tab_bc_gd:
        if kkh and kkh["lich_gd_chi_tiet"]:
            ds = doi_bang([{
                "Ngày": gd["ngay"].strftime("%d/%m/%Y"),
                "Loại giao dịch": gd["loai"],
                "Số tiền": gd["so_tien"],
                "Số dư sau giao dịch": gd["so_du_sau"],
            } for gd in sorted(kkh["lich_gd_chi_tiet"], key=lambda x: x["ngay"], reverse=True)],
                ["Số tiền", "Số dư sau giao dịch"]
            )
            bang_du_lieu(ds)
            tai_csv(T("Tải lịch sử giao dịch (CSV)"), ds, f"savora_giao_dich_{MA_TIEN}.csv")
        elif st.session_state.giao_dich:
            ds = doi_bang([{
                "Ngày": gd["ngay"].strftime("%d/%m/%Y"),
                "Loại giao dịch": gd["loai"],
                "Số tiền": gd["so_tien"],
            } for gd in sorted(st.session_state.giao_dich, key=lambda x: x["ngay"], reverse=True)], ["Số tiền"])
            bang_du_lieu(ds)
            tai_csv(T("Tải lịch sử giao dịch (CSV)"), ds, f"savora_giao_dich_{MA_TIEN}.csv")
        else:
            st.caption(T("Chưa có giao dịch nào."))

    with tab_bc_ls:
        if st.session_state.thay_doi_lai_suat:
            ds_lai = [{
                "Ngày hiệu lực": x["ngay"].strftime("%d/%m/%Y"),
                "Lãi suất mới": f"{x['lai_suat']:.2f}%"
            } for x in sorted(st.session_state.thay_doi_lai_suat, key=lambda x: x["ngay"])]
            bang_du_lieu(ds_lai)
            tai_csv(T("Tải lịch sử lãi suất (CSV)"), ds_lai, "savora_lai_suat.csv")
        else:
            st.caption(T("Chưa có thay đổi lãi suất."))


# ============================================================
# 17. CHÂN TRANG
# ============================================================

st.divider()
st.caption(f"{T('Chân trang')}")
