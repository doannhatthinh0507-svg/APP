import streamlit as st
import csv
import io
import html
from urllib.parse import quote
from datetime import date, datetime, timedelta
from calendar import monthrange

# ============================================================
# SAVORA 5.1 | ỨNG DỤNG MÔ PHỎNG QUẢN LÝ TIẾT KIỆM CÁ NHÂN
# Chỉ sử dụng Streamlit và thư viện chuẩn của Python
# ============================================================

st.set_page_config(
    page_title="SAVORA 5.1 | Ngân hàng số mô phỏng",
    page_icon=":material/diamond:",
    layout="wide",
    initial_sidebar_state="expanded"
)

# ============================================================
# 1. HỆ THỐNG THIẾT KẾ FINTECH (MÀU SẮC NHẤT QUÁN, TỐI GIẢN, TƯƠNG PHẢN CAO)
#    Chủ đạo: #15803D | Nền: #F4F7FA | Card: #FFFFFF
#    Chữ chính: #0F172A | Chữ phụ: #475569
#    Thành công: #15803D | Cảnh báo: #B45309 | Lỗi: #B91C1C
# ============================================================

st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Be+Vietnam+Pro:wght@400;500;600;700;800&display=swap');

:root {
    --sv-primary: #15803D;
    --sv-primary-hover: #166534;
    --sv-primary-soft: #DCFCE7;
    --sv-primary-tint: #ECFDF5;
    --sv-bg: #F4F7FA;
    --sv-surface: #FFFFFF;
    --sv-surface-subtle: #F8FAFC;
    --sv-border: #E2E8F0;
    --sv-text: #0F172A;
    --sv-text-muted: #475569;
    --sv-success: #15803D;
    --sv-warning: #B45309;
    --sv-warning-soft: #FEF3C7;
    --sv-danger: #B91C1C;
    --sv-danger-soft: #FEE2E2;
}

html, body, [class*="css"], .stApp, button, input, select, textarea {
    font-family: 'Be Vietnam Pro', -apple-system, BlinkMacSystemFont, "Segoe UI", sans-serif !important;
}

/* Đảm bảo nền sáng & chữ đậm tương phản tốt ngay cả khi thiết bị bật Dark Mode */
.stApp {
    background-color: var(--sv-bg);
    color: var(--sv-text);
}
header[data-testid="stHeader"] {
    background-color: transparent;
}
.block-container {
    max-width: 1240px;
    padding: 2rem 2.2rem 3.5rem 2.2rem;
}

/* Văn bản & nhãn widget luôn rõ nét */
h1, h2, h3, h4 {
    color: var(--sv-text) !important;
    font-weight: 700 !important;
    letter-spacing: -0.02em;
}
[data-testid="stMarkdownContainer"] p,
[data-testid="stMarkdownContainer"] li,
[data-testid="stWidgetLabel"] p,
[data-testid="stCheckbox"] p,
[data-testid="stToggle"] p,
[data-testid="stRadio"] p {
    color: var(--sv-text);
}
[data-testid="stCaptionContainer"] p {
    color: var(--sv-text-muted);
    font-size: 13px;
}

/* Sidebar cố định 270px */
section[data-testid="stSidebar"] {
    background-color: var(--sv-surface);
    border-right: 1px solid var(--sv-border);
    width: 270px !important;
    min-width: 270px !important;
    max-width: 270px !important;
}
section[data-testid="stSidebar"] > div {
    padding-top: 1.1rem;
    padding-left: 0.8rem;
    padding-right: 0.8rem;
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
    color: var(--sv-text);
    letter-spacing: -0.4px;
}
.sidebar-brand-ver {
    font-size: 11px;
    font-weight: 700;
    color: var(--sv-primary);
    background: var(--sv-primary-soft);
    padding: 2px 8px;
    border-radius: 999px;
}
.sidebar-brand-sub {
    font-size: 12px;
    color: var(--sv-text-muted);
    margin-bottom: 14px;
    padding-left: 4px;
}

/* Nhãn phân khu nhẹ trong Sidebar */
.nav-group-label {
    font-size: 11px;
    font-weight: 700;
    letter-spacing: 0.06em;
    text-transform: uppercase;
    color: #64748B;
    padding: 10px 6px 4px 6px;
}

/* Hộp gom nhóm nhẹ trong Sidebar */
section[data-testid="stSidebar"] [data-testid="stVerticalBlockBorderWrapper"] {
    background-color: var(--sv-surface-subtle) !important;
    border: 1px solid #EEF2F6 !important;
    border-radius: 14px !important;
    padding: 6px !important;
    box-shadow: none !important;
}
section[data-testid="stSidebar"] [data-testid="stVerticalBlockBorderWrapper"] > div {
    padding: 0 !important;
    gap: 3px !important;
}

/* Expander gọn gàng trong Sidebar */
section[data-testid="stSidebar"] [data-testid="stExpander"] {
    background-color: var(--sv-surface-subtle) !important;
    border: 1px solid var(--sv-border) !important;
    border-radius: 12px !important;
    box-shadow: none !important;
    margin-bottom: 6px !important;
    overflow: hidden;
}
section[data-testid="stSidebar"] [data-testid="stExpander"] details {
    border: none !important;
}
section[data-testid="stSidebar"] [data-testid="stExpander"] summary {
    padding: 8px 10px !important;
    min-height: 38px !important;
    background-color: transparent !important;
}
section[data-testid="stSidebar"] [data-testid="stExpander"] summary:hover {
    background-color: #EEF2F6 !important;
}
section[data-testid="stSidebar"] [data-testid="stExpander"] summary p {
    font-size: 13px !important;
    font-weight: 700 !important;
    color: var(--sv-text) !important;
    margin: 0 !important;
}
section[data-testid="stSidebar"] [data-testid="stExpanderDetails"] {
    padding: 4px 8px 10px 8px !important;
}

/* Sidebar Navigation: Chống xuống hàng tuyệt đối (nowrap) */
[class*="st-key-nav_item_"] button,
[class*="st-key-nav_active_"] button {
    border: none !important;
    box-shadow: none !important;
    border-radius: 10px !important;
    justify-content: flex-start !important;
    padding: 8px 10px !important;
    min-height: 40px !important;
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
    width: auto !important;
    gap: 6px !important;
}
[class*="st-key-nav_item_"] button p,
[class*="st-key-nav_active_"] button p {
    font-size: 13.5px !important;
    white-space: nowrap !important;
    overflow: hidden !important;
    text-overflow: ellipsis !important;
    margin: 0 !important;
    line-height: 1.3 !important;
}
[class*="st-key-nav_item_"] button {
    background-color: transparent !important;
}
[class*="st-key-nav_item_"] button:hover {
    background-color: #EEF2F6 !important;
}
[class*="st-key-nav_item_"] button p,
[class*="st-key-nav_item_"] button span {
    color: #1E293B !important;
    font-weight: 500 !important;
}
[class*="st-key-nav_active_"] button {
    background-color: var(--sv-primary-soft) !important;
}
[class*="st-key-nav_active_"] button:hover {
    background-color: var(--sv-primary-soft) !important;
}
[class*="st-key-nav_active_"] button p,
[class*="st-key-nav_active_"] button span {
    color: var(--sv-primary) !important;
    font-weight: 700 !important;
}

/* Nút Demo ở Sidebar */
[class*="st-key-demo_load_sb"] button {
    background-color: var(--sv-primary) !important;
    border: 1px solid var(--sv-primary) !important;
    border-radius: 10px !important;
    min-height: 38px !important;
}
[class*="st-key-demo_load_sb"] button:hover {
    background-color: var(--sv-primary-hover) !important;
    border-color: var(--sv-primary-hover) !important;
}
[class*="st-key-demo_load_sb"] button p,
[class*="st-key-demo_load_sb"] button span {
    color: #FFFFFF !important;
    font-size: 13px !important;
    font-weight: 600 !important;
}
[class*="st-key-demo_reset_sb"] button {
    background-color: var(--sv-surface) !important;
    border: 1px solid #CBD5E1 !important;
    border-radius: 10px !important;
    min-height: 38px !important;
}
[class*="st-key-demo_reset_sb"] button:hover {
    background-color: var(--sv-surface-subtle) !important;
    border-color: #94A3B8 !important;
}
[class*="st-key-demo_reset_sb"] button p,
[class*="st-key-demo_reset_sb"] button span {
    color: #334155 !important;
    font-size: 13px !important;
    font-weight: 600 !important;
}

/* Pill tóm tắt cài đặt ở chân Sidebar */
.sidebar-meta-pill {
    display: flex;
    align-items: center;
    justify-content: center;
    gap: 6px;
    background: var(--sv-surface-subtle);
    border: 1px solid var(--sv-border);
    border-radius: 999px;
    padding: 5px 10px;
    font-size: 12px;
    font-weight: 600;
    color: var(--sv-text-muted);
    margin-top: 4px;
}

/* Thanh chọn tab dạng viên thuốc mềm, nhắm tới bộ tab React Aria của Streamlit */
[role="tablist"] {
    width: fit-content !important;
    max-width: 100% !important;
    gap: 4px !important;
    background: #F3F7F4 !important;
    border: 1px solid #E7EEE9 !important;
    border-radius: 16px !important;
    padding: 5px !important;
    margin-bottom: 18px !important;
}
[role="tablist"] [role="tab"] {
    height: 42px !important;
    border: 1px solid transparent !important;
    border-bottom: 1px solid transparent !important;
    border-radius: 12px !important;
    padding: 0 17px !important;
    color: var(--sv-text-muted) !important;
    font-weight: 600 !important;
    font-size: 13.5px !important;
    background: transparent !important;
    background-image: none !important;
    box-shadow: none !important;
    text-decoration: none !important;
    transition: background-color 160ms ease, color 160ms ease, box-shadow 160ms ease;
}
[role="tablist"] [role="tab"]:hover {
    background: #EAF2EC !important;
    color: var(--sv-text) !important;
}
[role="tablist"] [role="tab"][aria-selected="true"] {
    background: #FFFFFF !important;
    background-image: none !important;
    border: 1px solid #E1EBE4 !important;
    color: var(--sv-primary) !important;
    font-weight: 700 !important;
    box-shadow: 0 2px 7px rgba(24, 76, 45, 0.08) !important;
    text-decoration: none !important;
}
[role="tablist"] [role="tab"][aria-selected="true"]::before,
[role="tablist"] [role="tab"][aria-selected="true"]::after,
[role="tablist"] .react-aria-SelectionIndicator,
[role="tablist"] [data-testid*="tab-highlight"],
[role="tablist"] [data-testid*="tabHighlight"],
[role="tablist"] [data-testid*="tab-indicator"] {
    display: none !important;
    content: none !important;
    border: 0 !important;
    opacity: 0 !important;
}

/* Thẻ kết quả gọn, dễ quét mắt trên các trang công cụ */
[data-testid="stMetric"] {
    background: var(--sv-surface) !important;
    border: 1px solid var(--sv-border) !important;
    border-radius: 15px !important;
    padding: 13px 15px !important;
    box-shadow: 0 4px 14px rgba(15, 23, 42, 0.035) !important;
    min-height: 88px;
}
[data-testid="stMetricLabel"] p {
    color: var(--sv-text-muted) !important;
    font-size: 12px !important;
    font-weight: 600 !important;
    line-height: 1.35 !important;
}
[data-testid="stMetricValue"] > div {
    color: var(--sv-text) !important;
    font-size: 21px !important;
    font-weight: 750 !important;
    letter-spacing: -0.025em !important;
}

/* Khung nhập liệu và khu vực xem kết quả */
[data-testid="stVerticalBlockBorderWrapper"] {
    border-color: var(--sv-border) !important;
    border-radius: 16px !important;
    background: var(--sv-surface) !important;
    box-shadow: 0 5px 18px rgba(15, 23, 42, 0.025) !important;
}
[data-testid="stExpander"] details {
    border: 1px solid var(--sv-border) !important;
    border-radius: 14px !important;
    background: var(--sv-surface) !important;
    overflow: hidden;
}
[data-testid="stExpander"] summary {
    min-height: 46px !important;
    padding: 10px 14px !important;
}
[data-testid="stDataFrame"] {
    border: 1px solid var(--sv-border) !important;
    border-radius: 14px !important;
    overflow: hidden !important;
    background: var(--sv-surface) !important;
}

/* Nút chọn nhanh mệnh giá (Preset Chips) */
[class*="st-key-chip_"] button {
    min-height: 30px !important;
    padding: 2px 8px !important;
    border-radius: 999px !important;
    border: 1px solid #CBD5E1 !important;
    background: var(--sv-surface-subtle) !important;
    box-shadow: none !important;
}
[class*="st-key-chip_"] button:hover {
    border-color: var(--sv-primary) !important;
    background: var(--sv-primary-tint) !important;
    transform: none !important;
}
[class*="st-key-chip_"] button p {
    font-size: 12px !important;
    font-weight: 600 !important;
    color: #334155 !important;
    white-space: nowrap !important;
}
[class*="st-key-chip_"] button:hover p {
    color: var(--sv-primary) !important;
}

/* Phân cấp tiêu đề trang & khu vực */
.page-header {
    display: flex;
    align-items: center;
    justify-content: space-between;
    flex-wrap: wrap;
    gap: 12px;
    margin-bottom: 16px;
}
.page-title {
    font-size: 26px;
    font-weight: 800;
    color: var(--sv-text);
    margin: 0;
    line-height: 1.25;
}
.page-sub {
    font-size: 14px;
    color: var(--sv-text-muted);
    margin-top: 4px;
}
.section-title {
    font-size: 17px;
    font-weight: 700;
    color: var(--sv-text);
    margin: 22px 0 12px 0;
}
.chart-title {
    font-size: 15px;
    font-weight: 700;
    color: var(--sv-text);
    margin-bottom: 8px;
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
    background: var(--sv-surface);
    border: 1px solid var(--sv-border) !important;
    border-radius: 14px !important;
    box-shadow: 0 2px 8px rgba(15, 23, 42, 0.03);
}
[data-testid="stMetric"], [data-testid="stForm"] {
    padding: 16px 18px;
}
[data-testid="stMetricLabel"] p {
    color: var(--sv-text-muted);
    font-size: 13px;
    font-weight: 500;
}
[data-testid="stMetricValue"] {
    color: var(--sv-text);
    font-weight: 700;
    font-size: 1.35rem;
}

/* Input & Selectbox */
.stTextInput input, .stNumberInput input, .stDateInput input {
    background: var(--sv-surface);
    color: var(--sv-text);
    -webkit-text-fill-color: var(--sv-text);
    border-radius: 10px;
}

/* Nút bấm chuẩn ở nội dung chính */
section.main .stButton button,
section[data-testid="stMain"] .stButton button,
.stDownloadButton button,
.stFormSubmitButton button {
    background: var(--sv-surface);
    border: 1px solid #CBD5E1;
    border-radius: 12px;
    min-height: 40px;
    transition: all 0.16s ease;
    box-shadow: 0 1px 2px rgba(15, 23, 42, 0.03);
}
section.main .stButton button:hover,
section[data-testid="stMain"] .stButton button:hover,
.stDownloadButton button:hover {
    border-color: var(--sv-primary);
    background: var(--sv-surface-subtle);
    transform: translateY(-1px);
}
section.main .stButton button p,
section[data-testid="stMain"] .stButton button p,
.stDownloadButton button p,
.stFormSubmitButton button p {
    color: var(--sv-text) !important;
    font-weight: 600;
    font-size: 14px;
}

/* Thẻ số dư Hero */
.hero-balance {
    position: relative;
    overflow: hidden;
    background: linear-gradient(115deg, #1E7E34 0%, #15803D 55%, #14532D 100%);
    border-radius: 16px;
    padding: 26px 28px;
    color: #FFFFFF;
    box-shadow: 0 8px 24px rgba(21, 128, 61, 0.16);
    margin-bottom: 14px;
}
.hero-balance-content {
    position: relative;
    z-index: 2;
}
.hero-title {
    font-size: 15px;
    font-weight: 600;
    color: rgba(255, 255, 255, 0.9);
    margin-bottom: 6px;
}
.hero-amount {
    font-size: 34px;
    font-weight: 800;
    letter-spacing: 0.2px;
    color: #FFFFFF;
    line-height: 1.15;
}
.hero-sub-row {
    display: flex;
    flex-wrap: wrap;
    gap: 22px;
    margin-top: 14px;
    font-size: 13px;
    color: rgba(255, 255, 255, 0.94);
}
.hero-svg-bg {
    position: absolute;
    right: 0;
    bottom: 0;
    height: 100%;
    width: 44%;
    opacity: 0.22;
    z-index: 1;
    pointer-events: none;
}

/* Thẻ chức năng (Feature Cards) cho Hub Gửi tiết kiệm */
.feature-card {
    background: var(--sv-surface);
    border: 1px solid var(--sv-border);
    border-radius: 16px;
    padding: 22px 20px 18px 20px;
    min-height: 196px;
    display: flex;
    flex-direction: column;
    justify-content: space-between;
    margin-bottom: 10px;
    box-shadow: 0 2px 10px rgba(15, 23, 42, 0.03);
}
.feature-icon {
    width: 46px;
    height: 46px;
    border-radius: 12px;
    background: var(--sv-primary-tint);
    color: var(--sv-primary);
    display: inline-flex;
    align-items: center;
    justify-content: center;
    margin-bottom: 12px;
}
.feature-title {
    font-size: 17px;
    font-weight: 700;
    color: var(--sv-text);
    margin-bottom: 6px;
}
.feature-desc {
    font-size: 13.5px;
    color: var(--sv-text-muted);
    line-height: 1.5;
    margin-bottom: 12px;
}
.feature-tag {
    display: inline-block;
    font-size: 12px;
    font-weight: 600;
    color: var(--sv-primary);
    background: var(--sv-primary-tint);
    padding: 3px 10px;
    border-radius: 999px;
}

/* Thanh chỉ dẫn bước (Step-by-step indicator) */
.step-bar {
    display: flex;
    flex-wrap: wrap;
    gap: 8px;
    margin-bottom: 16px;
}
.step-pill {
    display: inline-flex;
    align-items: center;
    gap: 7px;
    padding: 6px 12px;
    border-radius: 999px;
    background: var(--sv-surface);
    border: 1px solid var(--sv-border);
    font-size: 12.5px;
    font-weight: 600;
    color: var(--sv-text-muted);
}
.step-pill.is-current {
    color: var(--sv-primary);
    background: var(--sv-primary-soft);
    border-color: #86EFAC;
}
.step-pill.is-current .step-num,
.step-pill.is-done .step-num {
    background: var(--sv-primary);
    color: #FFFFFF;
}
.step-pill.is-upcoming { opacity: 0.72; }
.step-num {
    width: 20px;
    height: 20px;
    border-radius: 50%;
    background: var(--sv-primary-soft);
    color: var(--sv-primary);
    display: inline-flex;
    align-items: center;
    justify-content: center;
    font-size: 11.5px;
    font-weight: 800;
}
.step-heading {
    font-size: 14.5px;
    font-weight: 700;
    color: var(--sv-text);
    margin: 10px 0 8px 0;
    display: flex;
    align-items: center;
    gap: 8px;
}

/* Thẻ tóm tắt kết quả xem trước */
.preview-card {
    background: var(--sv-surface);
    border: 1.5px solid #BBF7D0;
    border-radius: 16px;
    padding: 20px 22px;
    box-shadow: 0 4px 16px rgba(21, 128, 61, 0.06);
    margin-bottom: 12px;
}
.preview-label {
    font-size: 12.5px;
    font-weight: 600;
    color: var(--sv-text-muted);
    margin-bottom: 4px;
}
.preview-total {
    font-size: 28px;
    font-weight: 800;
    color: var(--sv-primary);
    margin-bottom: 12px;
}
.preview-row {
    display: flex;
    justify-content: space-between;
    align-items: center;
    padding: 7px 0;
    border-top: 1px dashed var(--sv-border);
    font-size: 13.5px;
}
.preview-row span:first-child { color: var(--sv-text-muted); }
.preview-row span:last-child { color: var(--sv-text); font-weight: 700; }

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
.badge-active { background: var(--sv-primary-soft); color: var(--sv-primary); }
.badge-active .badge-dot { background: #16A34A; }
.badge-soon { background: var(--sv-warning-soft); color: var(--sv-warning); }
.badge-soon .badge-dot { background: #F59E0B; }
.badge-matured { background: #F1F5F9; color: var(--sv-text-muted); }
.badge-matured .badge-dot { background: #64748B; }
.badge-danger { background: var(--sv-danger-soft); color: var(--sv-danger); }
.badge-danger .badge-dot { background: #DC2626; }
.badge-info { background: var(--sv-primary-tint); color: #047857; }
.badge-info .badge-dot { background: #10B981; }

/* Thẻ sổ tiết kiệm trực quan (Passbook Card) */
.book-card {
    background: var(--sv-surface);
    border: 1px solid var(--sv-border);
    border-radius: 16px;
    padding: 18px 20px;
    box-shadow: 0 2px 8px rgba(15, 23, 42, 0.03);
    margin-bottom: 12px;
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
    color: var(--sv-text);
    line-height: 1.3;
}
.book-meta {
    font-size: 12.5px;
    color: var(--sv-text-muted);
    margin-top: 3px;
}
.book-grid {
    display: grid;
    grid-template-columns: repeat(3, 1fr);
    gap: 10px;
    padding: 12px 0;
    border-top: 1px dashed var(--sv-border);
    border-bottom: 1px dashed var(--sv-border);
    margin-bottom: 10px;
}
.book-k {
    font-size: 11.5px;
    color: var(--sv-text-muted);
    margin-bottom: 2px;
}
.book-v {
    font-size: 14.5px;
    font-weight: 700;
    color: var(--sv-text);
}
.book-v-green {
    color: var(--sv-primary);
}
.book-prog-bar {
    width: 100%;
    height: 7px;
    border-radius: 999px;
    background: var(--sv-border);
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
    color: var(--sv-text-muted);
}

/* Thẻ Summary Card */
.stat-card {
    background: var(--sv-surface);
    border: 1px solid var(--sv-border);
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
    background: var(--sv-primary-tint);
    color: var(--sv-primary);
    display: flex;
    align-items: center;
    justify-content: center;
    flex-shrink: 0;
}
.stat-label {
    font-size: 12.5px;
    color: var(--sv-text-muted);
    font-weight: 500;
    margin-bottom: 3px;
}
.stat-value {
    font-size: 18.5px;
    font-weight: 800;
    color: var(--sv-text);
}
.stat-sub {
    font-size: 12px;
    color: var(--sv-primary);
    font-weight: 600;
    margin-top: 2px;
}

/* Empty state thân thiện */
.empty-box {
    background: var(--sv-surface);
    border: 1px dashed #CBD5E1;
    border-radius: 16px;
    padding: 32px 24px;
    text-align: center;
    margin: 8px 0 12px 0;
}
.empty-icon {
    width: 50px;
    height: 50px;
    border-radius: 50%;
    background: var(--sv-primary-tint);
    color: var(--sv-primary);
    display: inline-flex;
    align-items: center;
    justify-content: center;
    margin-bottom: 10px;
}
.empty-title {
    font-size: 16px;
    font-weight: 700;
    color: var(--sv-text);
    margin-bottom: 4px;
}
.empty-text {
    font-size: 13.5px;
    color: var(--sv-text-muted);
}

/* Hộp hiển thị tiền bằng chữ */
.money-box {
    background: var(--sv-primary-tint);
    border: 1px solid #BBF7D0;
    border-radius: 12px;
    padding: 8px 14px;
    margin: -2px 0 10px 0;
}
.money-value {
    font-size: 15px;
    font-weight: 700;
    color: var(--sv-primary);
}
.money-note {
    font-size: 12px;
    color: #334155;
    margin-top: 2px;
}

/* Thẻ mục tiêu */
.goal-header {
    display: flex;
    justify-content: space-between;
    align-items: center;
    gap: 8px;
    margin-bottom: 8px;
}
.goal-name {
    font-size: 15.5px;
    font-weight: 700;
    color: var(--sv-text);
}

/* Responsive cho màn hình laptop nhỏ */
@media (max-width: 1366px) {
    .block-container {
        padding: 1.4rem 1.35rem 2.5rem 1.35rem;
    }
    .hero-amount { font-size: 26px; }
    .stat-value { font-size: 16px; }
    .book-grid { grid-template-columns: 1fr; }
    .stTabs [data-baseweb="tab-list"] { overflow-x: auto; flex-wrap: nowrap; }
    .stTabs [data-baseweb="tab"] { flex: 0 0 auto; }
    [role="tablist"] { overflow-x: auto; flex-wrap: nowrap; }
    [role="tablist"] [role="tab"] { flex: 0 0 auto; }
    .step-bar { gap: 6px; }
    .step-pill { padding: 5px 9px; font-size: 11.5px; }
}
@media (max-width: 900px) {
    section[data-testid="stSidebar"] {
        width: 250px !important;
        min-width: 250px !important;
        max-width: 250px !important;
    }
    .block-container { padding: 1rem 1rem 2rem 1rem; }
    .feature-card { min-height: 170px; padding: 18px 16px; }
    .hero-sub-row { gap: 10px 16px; }
}
@media (max-width: 720px) {
    .block-container { padding: 0.8rem 0.7rem 1.5rem 0.7rem; }
    .step-bar { gap: 4px; }
    .step-pill { padding: 4px 6px; font-size: 10.5px; }
    .step-num { width: 18px; height: 18px; }
    .hero-balance { padding: 20px 18px; }
    .hero-amount { font-size: 24px; overflow-wrap: anywhere; }
}

/* Mọi nút primary & vùng nền xanh: chữ và biểu tượng luôn màu trắng tương phản cao */
html body .stApp button[data-testid^="stBaseButton-primary"],
html body .stApp button[kind^="primary"],
html body .stApp [class*="st-key-demo_load_sb"] button {
    background: #15803D !important;
    border-color: #15803D !important;
}
html body .stApp button[data-testid^="stBaseButton-primary"]:hover,
html body .stApp button[kind^="primary"]:hover {
    background: #166534 !important;
    border-color: #166534 !important;
}
html body .stApp button[data-testid^="stBaseButton-primary"] *,
html body .stApp button[kind^="primary"] *,
html body .stApp [class*="st-key-demo_load_sb"] button *,
html body .stApp .hero-balance * {
    color: #FFFFFF !important;
    -webkit-text-fill-color: #FFFFFF !important;
}

/* ==========================================================
   SAVORA 5.1 UX POLISH | BẢO TOÀN MÀU SẮC & LOGIC NGHIỆP VỤ
   Lớp tinh chỉnh bổ sung: khả năng đọc, thao tác, responsive
   ========================================================== */
:root {
    --sv-radius-sm: 10px;
    --sv-radius-md: 14px;
    --sv-radius-lg: 18px;
    --sv-shadow-soft: 0 5px 18px rgba(15, 23, 42, .045);
    --sv-shadow-hover: 0 9px 24px rgba(15, 23, 42, .075);
}

/* Nhịp điệu trang: giảm cảm giác dày đặc khi cuộn */
.block-container {
    padding-top: clamp(1.15rem, 2.4vw, 2rem) !important;
    padding-bottom: 3rem !important;
}
[data-testid="stVerticalBlock"] > [data-testid="stElementContainer"] {
    scroll-margin-top: 1rem;
}
[data-testid="stVerticalBlock"] > [data-testid="stElementContainer"]:has(> [data-testid="stMarkdownContainer"] .section-title) {
    margin-top: .35rem;
}
.page-header { margin-bottom: 1.15rem; }
.page-title { line-height: 1.25; }
.page-sub { color: var(--sv-text-muted); line-height: 1.55; }
.section-title {
    font-size: 16px;
    font-weight: 750;
    letter-spacing: -.015em;
    color: var(--sv-text);
    margin: 1.15rem 0 .65rem;
}

/* Điều hướng: bỏ ép sidebar cố định, giữ chiều rộng hợp lý theo viewport */
section[data-testid="stSidebar"] {
    width: clamp(238px, 21vw, 278px) !important;
    min-width: 238px !important;
    max-width: 278px !important;
}
section[data-testid="stSidebar"] [data-testid="stSidebarContent"] {
    padding-bottom: 1.25rem;
}
section[data-testid="stSidebar"] [data-testid="stButton"] button {
    min-height: 42px;
}

/* Nút và vùng tương tác: trạng thái hover/focus rõ ràng, không nhảy layout */
.stApp button,
.stApp [role="button"] {
    transition: background-color .16s ease, border-color .16s ease,
                box-shadow .16s ease, color .16s ease !important;
}
.stApp button:focus-visible,
.stApp input:focus-visible,
.stApp textarea:focus-visible,
.stApp [role="combobox"]:focus-visible,
.stApp [role="tab"]:focus-visible {
    outline: 3px solid rgba(21, 128, 61, .28) !important;
    outline-offset: 2px !important;
}
.stApp [data-testid="stButton"] button {
    border-radius: 11px;
    font-weight: 650;
    min-height: 42px;
}
.stApp [data-testid="stButton"] button:not([kind="primary"]):hover {
    border-color: #94A3B8;
    box-shadow: 0 3px 10px rgba(15, 23, 42, .055);
}
.stApp button:disabled { opacity: .52 !important; cursor: not-allowed !important; }

/* Input: vùng bấm đủ cao, nền sạch, placeholder dễ phân biệt */
.stApp [data-testid="stTextInput"] input,
.stApp [data-testid="stNumberInput"] input,
.stApp [data-testid="stDateInput"] input,
.stApp [data-testid="stTextArea"] textarea,
.stApp [data-testid="stSelectbox"] [role="combobox"],
.stApp [data-testid="stMultiSelect"] [role="combobox"] {
    min-height: 42px;
    border-radius: 10px !important;
    color: var(--sv-text) !important;
    background: #FFFFFF !important;
}
.stApp input::placeholder,
.stApp textarea::placeholder { color: #94A3B8 !important; opacity: 1; }
[data-testid="stWidgetLabel"] p {
    font-size: 13px !important;
    font-weight: 650 !important;
    margin-bottom: .28rem !important;
}
[data-testid="stHelp"] { color: var(--sv-text-muted) !important; }

/* Card / container: phân tầng nhẹ, tránh hiệu ứng nặng */
[data-testid="stVerticalBlockBorderWrapper"] {
    border-radius: var(--sv-radius-lg) !important;
    box-shadow: var(--sv-shadow-soft) !important;
}
[data-testid="stVerticalBlockBorderWrapper"] > div {
    gap: .8rem;
}
.feature-card {
    border-radius: var(--sv-radius-lg) !important;
    box-shadow: var(--sv-shadow-soft);
    transition: transform .16s ease, box-shadow .16s ease;
}
.feature-card:hover {
    transform: translateY(-2px);
    box-shadow: var(--sv-shadow-hover);
}
[data-testid="stMetric"] { transition: box-shadow .16s ease, transform .16s ease; }
[data-testid="stMetric"]:hover { box-shadow: var(--sv-shadow-hover) !important; }

/* Tab và expander: không để nội dung bị bó hẹp trên màn hình nhỏ */
[role="tablist"] { max-width: 100%; }
[role="tablist"] [role="tab"] { flex-shrink: 0; }
[data-testid="stExpander"] details { border-radius: 13px !important; }
[data-testid="stExpander"] summary { min-height: 48px !important; }
[data-testid="stDataFrame"], [data-testid="stTable"] {
    max-width: 100%;
}
[data-testid="stDataFrame"] iframe { border-radius: 12px; }

/* Feedback: thông báo nhất quán, dễ nhận ra */
[data-testid="stAlert"] {
    border-radius: 12px !important;
    border-width: 1px !important;
    padding: .8rem 1rem !important;
}
[data-testid="stToast"] { border-radius: 12px !important; }
[data-testid="stProgressBar"] > div { border-radius: 999px; }
[data-testid="stProgressBar"] > div > div { border-radius: 999px; }

/* Tablet */
@media (max-width: 1100px) {
    .block-container { padding-left: 1.15rem !important; padding-right: 1.15rem !important; }
    .page-title { font-size: 24px; }
    .feature-card { min-height: 160px; }
}

/* Mobile: sidebar chuyển về dạng drawer tự nhiên của Streamlit,
   nội dung không bị ép theo chiều rộng desktop */
@media (max-width: 768px) {
    .block-container { padding: .8rem .85rem 1.6rem !important; }
    .page-title { font-size: 22px; }
    .page-header { gap: 8px; margin-bottom: .9rem; }
    .section-title { font-size: 15px; margin-top: .9rem; }
    .feature-card { min-height: 0; padding: 16px !important; }
    [role="tablist"] {
        width: 100% !important;
        overflow-x: auto !important;
        flex-wrap: nowrap !important;
        scrollbar-width: thin;
    }
    [role="tablist"] [role="tab"] { padding: 0 13px !important; }
    [data-testid="stMetric"] { min-height: 78px; padding: 11px 12px !important; }
    [data-testid="stMetricValue"] > div { font-size: 18px !important; }
    .stApp [data-testid="stButton"] button { min-height: 44px; }
    .hero-balance { border-radius: 16px !important; }
    .hero-amount { font-size: clamp(21px, 6vw, 28px) !important; }
}

/* Màn hình rất hẹp: tránh tràn ngang do các hàng KPI và nút */
@media (max-width: 480px) {
    .block-container { padding-left: .65rem !important; padding-right: .65rem !important; }
    .page-title { font-size: 20px; }
    .page-sub { font-size: 12.5px; }
    .step-bar { flex-wrap: wrap; }
    .step-pill { white-space: normal; }
    [data-testid="stMetricLabel"] p { font-size: 11px !important; }
    [data-testid="stMetricValue"] > div { font-size: 16px !important; overflow-wrap: anywhere; }
    .money-box { padding: 8px 10px; }
}

@media (prefers-reduced-motion: reduce) {
    *, *::before, *::after {
        scroll-behavior: auto !important;
        animation-duration: .01ms !important;
        animation-iteration-count: 1 !important;
        transition-duration: .01ms !important;
    }
}

</style>
""", unsafe_allow_html=True)

# ============================================================
# ICON LUCIDE NHÚNG NỘI BỘ (SVG Data URI - chạy offline 100%)
# ============================================================
SVG_PATHS = {
    "gem": '<path d="M6 3h12l4 6-10 13L2 9Z"/><path d="M11 3 8 9l4 13 4-13-3-6"/><path d="M2 9h20"/>',
    "house": '<path d="M15 21v-8a1 1 0 0 0-1-1h-4a1 1 0 0 0-1 1v8"/><path d="M3 10a2 2 0 0 1 .709-1.528l7-5.999a2 2 0 0 1 2.582 0l7 5.999A2 2 0 0 1 21 10v9a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2z"/>',
    "layers": '<path d="m12.83 2.18a2 2 0 0 0-1.66 0L2.6 6.08a1 1 0 0 0 0 1.83l8.58 3.91a2 2 0 0 0 1.66 0l8.58-3.9a1 1 0 0 0 0-1.83Z"/><path d="m22 17.65-9.17 4.16a2 2 0 0 1-1.66 0L2 17.65"/><path d="m22 12.65-9.17 4.16a2 2 0 0 1-1.66 0L2 12.65"/>',
    "landmark": '<line x1="3" x2="21" y1="22" y2="22"/><line x1="6" x2="6" y1="18" y2="11"/><line x1="10" x2="10" y1="18" y2="11"/><line x1="14" x2="14" y1="18" y2="11"/><line x1="18" x2="18" y1="18" y2="11"/><polygon points="12 2 20 7 4 7"/>',
    "piggy-bank": '<path d="M19 5c-1.5 0-2.8 1.4-3 2-3.5-1.5-11-.3-11 5 0 1.8 0 3 2 4.5V20h4v-2h3v2h4v-4c1-.5 1.7-1 2-2h2v-4h-2c0-1-.5-1.5-1-2V5z"/><path d="M2 9v1c0 1.1.9 2 2 2h1"/><path d="M16 11h.01"/>',
    "calendar-days": '<path d="M8 2v4"/><path d="M16 2v4"/><rect width="18" height="18" x="3" y="4" rx="2"/><path d="M3 10h18"/><path d="M8 14h.01"/><path d="M12 14h.01"/><path d="M16 14h.01"/><path d="M8 18h.01"/><path d="M12 18h.01"/><path d="M16 18h.01"/>',
    "chart-no-axes-column-increasing": '<line x1="12" x2="12" y1="20" y2="10"/><line x1="18" x2="18" y1="20" y2="4"/><line x1="6" x2="6" y1="20" y2="16"/>',
    "target": '<circle cx="12" cy="12" r="10"/><circle cx="12" cy="12" r="6"/><circle cx="12" cy="12" r="2"/>',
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
}

# 5 nhóm điều hướng chính rõ ràng, tối giản
MA_TRANG = {
    "Tổng quan": ("tongquan", "house"),
    "Gửi tiết kiệm": ("guitk", "piggy-bank"),
    "Kế hoạch tài chính": ("kehoach", "target"),
    "Theo dõi": ("theodoi", "calendar-days"),
    "Phân tích": ("phantich", "chart-no-axes-column-increasing"),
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
    nut("demo_load_sb", "database", 16, "#FFFFFF")
    nut("demo_load_ov", "database", 16, "#FFFFFF")
    nut("demo_load_td", "database", 16, "#FFFFFF")
    nut("demo_reset_sb", "refresh-cw", 16, "#475569")
    css.append(
        '.st-key-ngon_ngu label::before { content: ""; --i: var(--lc-languages); '
        'width: 16px; height: 16px; margin-right: 6px; color: #475569; }'
    )
    return "<style>" + "\n".join(css) + "</style>"


st.markdown(tao_css_icon(), unsafe_allow_html=True)

MAU_BIEU_DO = "#15803D"
MAU_BIEU_DO_PHU = "#86EFAC"

# ============================================================
# 2. DỮ LIỆU MẶC ĐỊNH & KHỞI TẠO SESSION STATE
#    Giữ nguyên toàn bộ key session_state hiện có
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
    "lam_phat_gia_dinh": 3.5,
    "thong_bao_demo": None,
    "bo_dem_id": 1,
    "danh_sach_so": [],
    "so_xem_truoc": None,
    "danh_sach_tich_luy": [],
    "tl_xem_truoc": None,
    "danh_sach_vi_kkh": [],
    "kkh_hien_tai_id": None,
    "giao_dich": [],
    "thay_doi_lai_suat": [],
    "kkh_tham_so": {
        "tien_goc": 50_000_000.0,
        "lai_suat": 0.5,
        "ngay_bat_dau": date.today(),
        "so_thang": 12
    },
    "ket_qua_khong_ky_han": None,
    "kkh_can_tinh_lai": False,
    "ket_qua_so_sanh": None,
    "danh_sach_muc_tieu": [],
    "ty_gia": {m: t["ty_gia"] for m, t in NGOAI_TE.items()},
    # Trạng thái UI bổ sung (không ảnh hưởng dữ liệu nghiệp vụ)
    "che_do_nang_cao": False,
    "loai_gui_dang_chon": None,
    "ckh_wizard_step": 1,
    "ckh_wizard_language": "vi",
    "ckh_wizard_data": {
        "tien_goc": 100_000_000.0,
        "ten_so": "",
        "ky_han": 12,
        "cach_tra_lai": "Nhận lãi cuối kỳ",
        "ngay_gui": date.today(),
        "lai_suat": float(LAI_SUAT_MAU[12]),
        "tan_suat": "Hàng tháng",
    },
    "wallet_wizard_step": 1,
    "wallet_wizard_data": {
        "tien_goc": 50_000_000.0,
        "ten_so": "",
        "ngay_bat_dau": date.today(),
        "lai_suat": 0.5,
        "so_thang": 12,
    },
    "tl_wizard_step": 1,
    "tl_wizard_data": {
        "von_ban_dau": 10_000_000.0,
        "gop_hang_thang": 3_000_000.0,
        "ten_so": "",
        "so_thang": 12,
        "lai_suat": 5.4,
        "thoi_diem_gop": "Góp đầu tháng",
        "ngay_bat_dau": date.today(),
    },
    "kkh_hanh_dong": None,
    "mt_mo_form_tao": False,
    "_cho_xac_nhan_xoa": None,
}

for khoa, gia_tri in MAC_DINH_STATE.items():
    if khoa not in st.session_state:
        st.session_state[khoa] = gia_tri

# Bảo toàn trạng thái toggle giữa các trang
st.session_state.hien_so_du = st.session_state.hien_so_du
st.session_state.che_do_nang_cao = st.session_state.che_do_nang_cao
if st.session_state.trang not in MA_TRANG:
    st.session_state.trang = "Tổng quan"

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
    # 5 nhóm menu chính & Chế độ giao diện
    'Chọn sản phẩm': ('Choose a product', '选择产品', '商品を選択', '상품 선택', 'Choisir un produit', 'Elegir producto'),
    'Thiết lập': ('Set up', '设置', '設定', '설정', 'Paramétrer', 'Configurar'),
    'Xem trước': ('Preview', '预览', 'プレビュー', '미리 보기', 'Aperçu', 'Vista previa'),
    'Quay lại': ('Back', '返回', '戻る', '뒤로', 'Retour', 'Volver'),
    'Tiếp tục': ('Continue', '继续', '続ける', '계속', 'Continuer', 'Continuar'),
    'Sổ tiết kiệm 12 tháng': ('12-month savings account', '12个月储蓄存单', '12か月定期預金', '12개월 정기예금', 'Livret d’épargne 12 mois', 'Ahorro a 12 meses'),
    'Thông tin đã lưu nháp, bạn có thể quay lại mà không mất dữ liệu.': (
        'Your details are saved as a draft, so you can return without losing them.',
        '信息已保存为草稿，返回时不会丢失。',
        '入力内容は下書き保存され、戻っても失われません。',
        '입력 내용이 임시 저장되어 돌아와도 유지됩니다.',
        'Vos informations sont enregistrées en brouillon et seront conservées si vous revenez.',
        'Los datos se guardan como borrador para que puedas volver sin perderlos.'
    ),
    'Kiểm tra lại thông tin trước khi xác nhận tạo sổ.': (
        'Review the details before confirming the savings book.',
        '请在确认创建存单前检查信息。',
        '口座の作成を確定する前に内容をご確認ください。',
        '통장 생성을 확정하기 전에 정보를 확인하세요.',
        'Vérifiez les informations avant de confirmer la création du livret.',
        'Revisa los datos antes de confirmar la creación de la cuenta.'
    ),
    'Vui lòng nhập thông tin khoản gửi trước khi xem trước.': (
        'Enter the savings details before viewing the preview.',
        '请先填写存款信息，再查看预览。',
        'プレビューの前に預入情報を入力してください。',
        '미리 보기 전에 예치 정보를 입력하세요.',
        'Saisissez les informations du dépôt avant l’aperçu.',
        'Ingresa los datos del depósito antes de ver la vista previa.'
    ),
    'Tổng quan': ('Overview', '总览', '概要', '개요', 'Aperçu', 'Resumen'),
    'Gửi tiết kiệm': ('Save money', '办理储蓄', '貯蓄をはじめる', '저축하기', 'Épargner', 'Ahorrar'),
    'Kế hoạch tài chính': ('Financial plan', '财务规划', '資金計画', '재무 계획', 'Plan financier', 'Plan financiero'),
    'Đặt mục tiêu, ước tính khoản góp hàng tháng hoặc chia vốn thành nhiều kỳ hạn.': ('Set a goal, estimate a monthly contribution, or split your funds across terms.', '设定目标、估算每月存款，或将资金分配到不同期限。', '目標設定、毎月の積立額の試算、または資金の期間別配分ができます。', '목표를 세우고 월 저축액을 계산하거나 자금을 기간별로 나눌 수 있습니다.', 'Définissez un objectif, estimez une contribution mensuelle ou répartissez vos fonds par durée.', 'Define una meta, calcula el aporte mensual o reparte tus fondos por plazos.'),
    'Theo dõi': ('Track & manage', '账户跟踪', '口座管理', '관리 및 추적', 'Suivi', 'Seguimiento'),
    'Xem sổ sắp đến hạn, quản lý khoản tiết kiệm và xem lại giao dịch.': ('See upcoming maturities, manage your savings, and review transactions.', '查看即将到期的存款、管理储蓄并回顾交易。', '満期が近い口座を確認し、預金を管理して取引を振り返れます。', '만기 예정 상품을 확인하고 저축을 관리하며 거래 내역을 볼 수 있습니다.', 'Consultez les échéances, gérez vos épargnes et retrouvez vos transactions.', 'Consulta los vencimientos, administra tus ahorros y revisa tus movimientos.'),
    'Phân tích': ('Analytics', '财务分析', '分析ツール', '분석 및 도구', 'Analyses', 'Análisis'),
    'So sánh phương án, tìm hiểu lãi kép và sức mua, rồi xem báo cáo danh mục.': ('Compare options, explore compound interest and purchasing power, then review your portfolio.', '比较方案、了解复利和购买力，并查看资产组合报告。', 'プランを比較し、複利と購買力を確認して、資産レポートを見られます。', '상품을 비교하고 복리와 구매력을 살펴본 뒤 포트폴리오 보고서를 확인하세요.', 'Comparez les options, découvrez les intérêts composés et le pouvoir d’achat, puis consultez votre rapport.', 'Compara opciones, explora el interés compuesto y el poder adquisitivo, y revisa tu informe.'),
    'Điều hướng': ('Navigation', '主导航', 'ナビゲーション', '메뉴', 'Navigation', 'Navegación'),
    'Chế độ giao diện': ('Interface mode', '界面模式', '表示モード', '화면 모드', 'Mode d’affichage', 'Modo de vista'),
    'Chế độ nâng cao': ('Advanced mode', '高级模式', '詳細モード', '고급 모드', 'Mode avancé', 'Modo avanzado'),
    'Chế độ cơ bản': ('Basic mode', '基础模式', '基本モード', '기본 모드', 'Mode simple', 'Modo básico'),
    'Đang dùng chế độ cơ bản': ('Basic mode: focused essentials', '基础模式：仅显示核心选项', '基本モード：必要な項目のみ表示', '기본 모드: 핵심 기능 중심', 'Mode simple : l’essentiel uniquement', 'Modo básico: solo lo esencial'),
    'Đang dùng chế độ nâng cao': ('Advanced mode: full controls & schedules', '高级模式：显示全部参数与明细', '詳細モード：全設定と明細を表示', '고급 모드: 세부 설정 및 전체 내역', 'Mode avancé : options complètes', 'Modo avanzado: control total'),
    'Cài đặt': ('Settings', '设置', '設定', '설정', 'Paramètres', 'Configuración'),
    'Chế độ demo': ('Demo mode', '演示模式', 'デモモード', '데모 모드', 'Mode démo', 'Modo demo'),
    'Nạp dữ liệu mẫu': ('Load sample data', '加载示例数据', 'サンプルを読込', '샘플 데이터 로드', 'Charger exemples', 'Cargar datos demo'),
    'Đặt lại dữ liệu': ('Reset data', '重置数据', 'データをリセット', '데이터 초기화', 'Réinitialiser', 'Restablecer datos'),
    'Đã nạp dữ liệu mẫu thành công!': ('Sample data loaded!', '示例数据加载成功！', 'サンプルデータを読み込みました！', '샘플 데이터를 불러왔습니다!', 'Données d’exemple chargées !', '¡Datos de muestra cargados!'),
    'Đã đặt lại toàn bộ dữ liệu.': ('All data has been reset.', '已重置所有数据。', 'すべてのデータをリセットしました。', '모든 데이터가 초기화되었습니다.', 'Toutes les données ont été réinitialisées.', 'Todos los datos se han restablecido.'),
    'Loại tiền tệ': ('Currency', '货币单位', '通貨', '통화', 'Devise', 'Moneda'),
    'Lạm phát giả định (%/năm)': ('Assumed inflation (%/year)', '假设通胀率 (%/年)', '想定インフレ率 (%/年)', '가정 물가상승률 (%/년)', 'Inflation supposée (%/an)', 'Inflación supuesta (%/año)'),
    'Nền tảng mô phỏng tiết kiệm cá nhân': ('Personal savings simulator', '个人储蓄模拟平台', '個人貯蓄シミュレーター', '개인 저축 시뮬레이터', 'Simulateur d’épargne', 'Simulador de ahorro'),
    'Chỉnh các thông số bên dưới để xem kết quả mô phỏng.': ('Adjust the settings below to see your simulation results.', '调整以下参数以查看模拟结果。', '以下の設定を調整すると、シミュレーション結果を確認できます。', '아래 설정을 조정하면 시뮬레이션 결과를 볼 수 있습니다.', 'Ajustez les paramètres ci-dessous pour voir le résultat de la simulation.', 'Ajusta los parámetros para ver los resultados de la simulación.'),
    'Kết quả mô phỏng': ('Simulation results', '模拟结果', 'シミュレーション結果', '시뮬레이션 결과', 'Résultats de la simulation', 'Resultados de la simulación'),
    'Tổng quan danh mục': ('Portfolio overview', '储蓄组合概览', '資産運用の概要', '저축 포트폴리오 개요', 'Vue d’ensemble du portefeuille', 'Resumen de la cartera'),
    'Số dư thuần từ giao dịch': ('Net transaction amount', '交易净额', '取引の純額', '거래 순액', 'Solde net des transactions', 'Importe neto de transacciones'),
    'Tỷ giá tham khảo (mô phỏng), không kết nối trực tuyến.': ('Reference rate (simulated), not live online.', '参考汇率（模拟），未联网实时更新。', '参考レート（模擬）、オンライン未接続。', '참고 환율(모의), 실시간 연동 아님.', 'Taux indicatif (simulé), hors ligne.', 'Tasa de referencia (simulada), sin conexión.'),
    'Phiên bản SAVORA 5.1': ('SAVORA version 5.1', 'SAVORA 5.1 版本', 'SAVORA バージョン 5.1', 'SAVORA 버전 5.1', 'Version SAVORA 5.1', 'Versión SAVORA 5.1'),
    'tháng': ('months', '个月', 'か月', '개월', 'mois', 'meses'),
    'ngày': ('days', '天', '日', '일', 'jours', 'días'),

    # Xác nhận xóa & Loading
    'Xác nhận xóa': ('Confirm delete', '确认删除', '削除を確定', '삭제 확인', 'Confirmer la suppression', 'Confirmar eliminación'),
    'Hủy': ('Cancel', '取消', 'キャンセル', '취소', 'Annuler', 'Cancelar'),
    'Bạn có chắc muốn xóa mục này? Thao tác không thể hoàn tác.': (
        'Are you sure you want to delete this item? This cannot be undone.',
        '确定要删除此项吗？此操作无法撤销。',
        '本当に削除しますか？この操作は元に戻せません。',
        '정말 삭제하시겠습니까? 이 작업은 되돌릴 수 없습니다.',
        'Voulez-vous vraiment supprimer cet élément ? Action irréversible.',
        '¿Seguro que deseas eliminar esto? No se puede deshacer.'
    ),
    'Bạn có chắc muốn đặt lại toàn bộ dữ liệu mô phỏng?': (
        'Are you sure you want to reset all simulated data?',
        '确定要重置所有模拟数据吗？',
        'すべてのシミュレーションデータをリセットしますか？',
        '모든 모의 데이터를 초기화하시겠습니까?',
        'Voulez-vous vraiment réinitialiser toutes les données ?',
        '¿Seguro que deseas restablecer todos los datos?'
    ),
    'Đang xử lý dữ liệu...': ('Processing data...', '正在处理数据...', 'データを処理しています...', '데이터를 처리하는 중...', 'Traitement en cours...', 'Procesando datos...'),

    # Tổng quan (Overview)
    'Tổng tài sản tiết kiệm': ('Total savings wealth', '储蓄总资产', '総貯蓄資産', '총 저축 자산', 'Patrimoine d’épargne', 'Patrimonio de ahorro'),
    'Tổng vốn đã gửi': ('Total deposited capital', '累计存入本金', '総預入元本', '총 예치 원금', 'Capital total déposé', 'Capital total depositado'),
    'Lãi dự kiến': ('Expected interest', '预计利息', '予想利息', '예상 이자', 'Intérêts prévus', 'Interés previsto'),
    'Lãi đã tích lũy / đã nhận': ('Accrued / paid interest', '已累计/已领利息', '累計・受取済利息', '누적/수령 완료 이자', 'Intérêts acquis / versés', 'Interés acumulado / cobrado'),
    'Sổ đang hoạt động': ('Active savings books', '进行中的存单', '運用中の口座数', '진행 중인 통장', 'Livrets actifs', 'Depósitos activos'),
    'Các khoản sắp đến ngày đáo hạn': ('Upcoming maturities', '即将到期的款项', '満期ま近の預金', '만기 임박 예금', 'Échéances proches', 'Vencimientos próximos'),
    'Bắt đầu hành trình tiết kiệm của bạn': ('Start your savings journey', '开启您的储蓄之旅', '貯蓄シミュレーションを始めましょう', '첫 저축을 시작해 보세요', 'Démarrez votre épargne', 'Comienza tu plan de ahorro'),
    'Tạo khoản tiết kiệm đầu tiên chỉ trong vài bước hoặc nạp dữ liệu mẫu để trải nghiệm ngay.': (
        'Create your first savings deposit in a few steps or load sample data to explore right away.',
        '只需几步即可创建您的第一笔储蓄，或加载示例数据立即体验。',
        '数ステップで最初の貯蓄を作成するか、サンプルデータを読み込んで体験できます。',
        '몇 단계만으로 첫 저축을 만들거나 샘플 데이터를 불러와 바로 체험해 보세요.',
        'Créez votre premier dépôt en quelques étapes ou chargez des exemples.',
        'Crea tu primer depósito en pocos pasos o carga datos de muestra.'
    ),
    '+ Gửi tiết kiệm ngay': ('+ Start saving now', '+ 立即开始储蓄', '+ 今すぐ貯蓄を作成', '+ 지금 저축 시작하기', '+ Commencer à épargner', '+ Empezar a ahorrar'),
    'Xem tất cả': ('View all', '查看全部', 'すべて見る', '전체 보기', 'Voir tout', 'Ver todo'),
    'Hành động nhanh': ('Quick actions', '快捷操作', 'クイック操作', '빠른 실행', 'Actions rapides', 'Acciones rápidas'),
    'Hiện số dư': ('Show balance', '显示余额', '残高を表示', '잔액 표시', 'Afficher le solde', 'Mostrar saldo'),
    'Tổng tiền gốc': ('Total principal', '本金总额', '元本合計', '총 원금', 'Capital total', 'Capital total'),
    'Tổng tiền lãi': ('Total interest', '利息总额', '利息合計', '총 이자', 'Intérêts totaux', 'Interés total'),
    'Tiến độ mục tiêu tiết kiệm': ('Savings goals progress', '储蓄目标进度', '貯蓄目標の進捗', '저축 목표 진행률', 'Progrès des objectifs', 'Progreso de metas'),
    'Cảnh báo đáo hạn': ('Maturity alert', '到期提醒', '満期アラート', '만기 알림', 'Alerte d’échéance', 'Alerta de vencimiento'),
    'Có sổ tiết kiệm sắp đáo hạn trong 30 ngày tới': ('Savings book(s) maturing within 30 days', '有存单将在未来30天内到期', '30日以内に満期を迎える口座があります', '30일 이내 만기 예정 예금이 있습니다', 'Livret(s) arrivant à échéance sous 30 jours', 'Depósito(s) por vencer en 30 días'),
    'Xem lịch đáo hạn': ('View maturity schedule', '查看到期日历', '満期予定を見る', '만기 일정 보기', 'Voir l’échéancier', 'Ver vencimientos'),
    'Biểu đồ tổng quan tài sản theo thời gian': ('Total wealth over time', '资产随时间变化趋势', '総資産の推移グラフ', '시간에 따른 총 자산 추이', 'Évolution du patrimoine', 'Evolución del patrimonio'),
    'Mốc thời gian': ('Date', '时间点', '日付', '날짜', 'Date', 'Fecha'),
    'Số dư dự kiến': ('Projected balance', '预计余额', '予想残高', '예상 잔액', 'Solde prévu', 'Saldo proyectado'),
    'Lãi đã nhận định kỳ': ('Periodic interest paid', '已领取定期利息', '受取済の定期利息', '정기 수령 이자', 'Intérêts versés', 'Interés cobrado'),

    # Hub Gửi tiết kiệm (3 Feature Cards)
    'Chọn hình thức tiết kiệm phù hợp với bạn': ('Choose the savings type that fits your needs', '选择适合您的储蓄方式', '目的に合う預金タイプを選択してください', '나에게 맞는 저축 방식을 선택하세요', 'Choisissez votre formule d’épargne', 'Elige el tipo de ahorro ideal para ti'),
    'Tiết kiệm có kỳ hạn': ('Term deposit', '定期存款', '定期預金', '정기예금', 'Dépôt à terme', 'Plazo fijo'),
    'Tiết kiệm không kỳ hạn': ('Demand deposit', '活期存款', '普通預金', '자유입출금', 'Dépôt à vue', 'A la vista'),
    'Tiết kiệm tích lũy': ('Recurring savings', '零存整取', '積立預金', '정기적금', 'Épargne programmée', 'Ahorro recurrente'),
    'Mô tả có kỳ hạn': ('Deposit a fixed lump sum for a chosen term to earn higher, predictable interest.', '一次性存入固定金额并锁定周期，享受更高且稳定的定期利率。', 'まとまった資金を一定期間預けて、高めで安定した金利を得られます。', '목돈을 정해진 기간 예치해 높고 안정적인 이자를 받습니다.', 'Placez un montant fixe sur une durée choisie pour un taux plus élevé.', 'Deposita un monto fijo a plazo para obtener una tasa más alta.'),
    'Mô tả không kỳ hạn': ('Flexible savings wallet: deposit or withdraw any time while earning daily interest.', '灵活储蓄钱包：随时存取资金，按日余额计息并月末结息。', 'いつでも入出金できる柔軟な預金ウォレット。日次で利息が貯まります。', '언제든 자유롭게 입출금하며 매일 이자가 쌓이는 저축 지갑입니다.', 'Portefeuille souple : déposez ou retirez à tout moment avec intérêts quotidiens.', 'Billetera flexible: ingresa o retira cuando quieras con interés diario.'),
    'Mô tả tích lũy': ('Build wealth steadily with automatic monthly contributions and compounding interest.', '每月定额存入一笔资金，通过复利稳步积累未来的财务储备。', '毎月決まった額をコツコツ積み立て、複利で着実に資産を育てます。', '매월 일정 금액을 꾸준히 납입해 복리로 목돈을 마련합니다.', 'Versez un montant régulier chaque mois pour bâtir votre épargne.', 'Aporta un monto fijo cada mes para hacer crecer tu ahorro.'),
    'Lãi suất từ 2,0% – 5,9%/năm': ('Rates 2.0% – 5.9%/year', '年利率 2.0% – 5.9%', '年利 2.0% – 5.9%', '연 2.0% – 5.9%', 'Taux 2,0 % – 5,9 %/an', 'Tasas 2,0% – 5,9%/año'),
    'Rút linh hoạt 24/7': ('Withdraw anytime', '随时灵活支取', 'いつでも入出金可', '수시 입출금 가능', 'Retrait libre', 'Retiro flexible'),
    'Góp đều hàng tháng': ('Monthly contributions', '每月定期定额', '毎月の定額積立', '매월 정기 적립', 'Versements mensuels', 'Aportes mensuales'),
    'Chọn có kỳ hạn': ('Start term deposit', '选择定期存款', '定期預金を選ぶ', '정기예금 선택', 'Choisir à terme', 'Elegir plazo fijo'),
    'Mở ví không kỳ hạn': ('Open savings wallet', '打开活期钱包', '普通預金を開く', '자유입출금 열기', 'Ouvrir dépôt à vue', 'Abrir a la vista'),
    'Tạo ví không kỳ hạn': ('Create a flexible savings wallet', '新建活期储蓄钱包', '普通預金口座を作成', '자유입출금 지갑 만들기', 'Créer un portefeuille souple', 'Crear una billetera flexible'),
    'Tên ví tiết kiệm': ('Wallet name', '储蓄钱包名称', '預金口座名', '저축 지갑 이름', 'Nom du portefeuille', 'Nombre de la billetera'),
    'Vui lòng nhập tên ví tiết kiệm.': ('Please enter a wallet name.', '请输入储蓄钱包名称。', '預金口座名を入力してください。', '저축 지갑 이름을 입력하세요.', 'Veuillez saisir un nom de portefeuille.', 'Escribe un nombre para la billetera.'),
    'Quản lý ví': ('Manage wallet', '管理钱包', '口座を管理', '지갑 관리', 'Gérer le portefeuille', 'Administrar billetera'),
    '+ Tạo ví không kỳ hạn mới': ('+ Create another wallet', '+ 新建活期钱包', '+ 普通預金を新規作成', '+ 새 지갑 만들기', '+ Créer un autre portefeuille', '+ Crear otra billetera'),
    'Ví không kỳ hạn không có ngày đáo hạn; thông tin ví được hiển thị bên dưới.': ('Flexible wallets have no maturity date; see their details below.', '活期钱包没有到期日，详情见下方。', '普通預金口座に満期日はありません。詳細は下をご覧ください。', '자유입출금 지갑에는 만기일이 없습니다. 아래에서 확인하세요.', 'Les portefeuilles souples n’ont pas de date d’échéance ; détails ci-dessous.', 'Las billeteras flexibles no tienen fecha de vencimiento; consulta los detalles abajo.'),
    'Chọn tích lũy': ('Start recurring plan', '选择零存整取', '積立預金を選ぶ', '정기적금 선택', 'Choisir programmée', 'Elegir recurrente'),
    '← Chọn hình thức khác': ('← Choose another type', '← 选择其他储蓄方式', '← 別の預金タイプを選ぶ', '← 다른 저축 방식 선택', '← Autre formule', '← Elegir otro tipo'),

    # 3.1. Tiết kiệm có kỳ hạn (Step-by-Step)
    'Bước 1: Nhập số tiền muốn gửi': ('Step 1: Enter deposit amount', '第1步：输入存款金额', 'ステップ1：預入金額を入力', '1단계: 예치 금액 입력', 'Étape 1 : Montant à déposer', 'Paso 1: Monto a depositar'),
    'Bước 2: Chọn kỳ hạn gửi': ('Step 2: Choose term length', '第2步：选择存款期限', 'ステップ2：預入期間を選択', '2단계: 예치 기간 선택', 'Étape 2 : Durée du dépôt', 'Paso 2: Elegir plazo'),
    'Bước 3: Chọn hình thức nhận lãi': ('Step 3: Choose interest payout', '第3步：选择付息方式', 'ステップ3：利払方法を選択', '3단계: 이자 수령 방식 선택', 'Étape 3 : Versement des intérêts', 'Paso 3: Pago de intereses'),
    'Bước 4: Xem trước & Lưu': ('Step 4: Preview & Save', '第4步：预览并保存', 'ステップ4：プレビューと保存', '4단계: 미리보기 및 저장', 'Étape 4 : Aperçu & Enregistrer', 'Paso 4: Vista previa y guardar'),
    'Số tiền': ('Amount', '金额', '金額', '금액', 'Montant', 'Monto'),
    'Kỳ hạn': ('Term', '期限', '期間', '기간', 'Durée', 'Plazo'),
    'Nhận lãi': ('Payout', '付息', '利払', '이자', 'Intérêts', 'Interés'),
    'Xác nhận': ('Confirm', '确认', '確定', '확인', 'Confirmer', 'Confirmar'),
    'Tùy chọn nâng cao': ('Advanced options', '高级选项', '詳細オプション', '고급 옵션', 'Options avancées', 'Opciones avanzadas'),
    'Xác nhận lưu khoản tiết kiệm': ('Confirm & save deposit', '确认保存该定期存单', 'この定期預金を保存する', '정기예금 저장 확인', 'Confirmer et enregistrer', 'Confirmar y guardar depósito'),
    'Giải thích cuối kỳ': ('Receive both principal and all interest together at maturity.', '到期日一次性领取全部本金和利息。', '満期日に元本と利息を一括で受け取ります。', '만기일에 원금과 이자를 한 번에 수령합니다.', 'Capital et intérêts versés ensemble à l’échéance.', 'Recibe capital e intereses juntos al vencimiento.'),
    'Giải thích hàng tháng': ('Receive interest every month; principal stays until maturity.', '每月领取利息，本金保留至到期日。', '毎月利息を受け取り、元本は満期まで維持されます。', '매월 이자를 받고 원금은 만기까지 유지됩니다.', 'Intérêts versés chaque mois, capital conservé.', 'Intereses cada mes; el capital queda hasta el vencimiento.'),
    'Giải thích tái tục': ('Interest is added to principal periodically to earn compound returns.', '利息定期滚入本金继续计息（复利增长）。', '利息を定期的に元本へ組み入れ複利運用します。', '이자가 주기적으로 원금에 합산되어 복리로 늘어납니다.', 'Les intérêts sont réinvestis pour générer des intérêts composés.', 'Los intereses se reinvierten generando interés compuesto.'),
    'Tooltip kỳ hạn': ('Longer terms usually offer higher annual rates, while shorter terms keep your cash accessible sooner.', '期限越长通常年利率越高，期限越短则资金流动性更强。', '期間が長いほど金利は高くなる傾向があり、短いほど資金を早く使えます。', '기간이 길수록 금리가 높은 편이며, 짧을수록 자금 회수가 빠릅니다.', 'Les durées longues offrent un taux plus élevé ; les courtes plus de liquidité.', 'Plazos más largos suelen dar mayor tasa; los cortos mayor liquidez.'),
    'Tooltip lãi suất': ('Annual interest rate used for simulation (calculated by actual days / 365).', '用于模拟计算的年利率（按实际天数 / 365 计息）。', 'シミュレーション用の年利率（実日数/365日基準）。', '시뮬레이션용 연 이율 (실제 일수 / 365 기준).', 'Taux annuel simulé (calculé sur jours réels / 365).', 'Tasa anual simulada (días reales / 365).'),
    'Tooltip quy ước 365': ('Interest formula: Balance × Annual rate × Actual days / 365.', '计息公式：本金 × 年利率 × 实际天数 / 365。', '計算式：残高 × 年利率 × 実日数 ÷ 365。', '계산 공식: 잔액 × 연 이율 × 실제 일수 / 365.', 'Formule : Solde × Taux annuel × Jours réels / 365.', 'Fórmula: Saldo × Tasa anual × Días reales / 365.'),
    'Xem trước kết quả': ('Result preview', '结果预览', '計算プレビュー', '결과 미리보기', 'Aperçu du résultat', 'Vista previa'),
    'Tổng số tiền nhận được': ('Total amount received', '到期实得总额', '総受取額', '총 수령액', 'Montant total reçu', 'Total recibido'),
    'Tiền lãi dự kiến': ('Expected interest', '预计利息', '予想利息', '예상 이자', 'Intérêts prévus', 'Interés previsto'),
    'Ngày đáo hạn': ('Maturity date', '到期日', '満期日', '만기일', 'Date d’échéance', 'Fecha de vencimiento'),
    'Tên sổ tiết kiệm': ('Savings book name', '存单名称', '口座名', '통장 이름', 'Nom du livret', 'Nombre del depósito'),
    'Ví dụ: Sổ tiết kiệm 12 tháng': ('e.g. 12-Month Savings', '例如：12个月定期存单', '例：12か月定期預金', '예: 12개월 정기예금', 'Ex. : Livret 12 mois', 'Ej.: Depósito 12 meses'),
    'Vui lòng nhập tên sổ tiết kiệm.': ('Please enter a savings book name.', '请输入存单名称。', '口座名を入力してください。', '통장 이름을 입력하세요.', 'Veuillez saisir un nom.', 'Ingresa un nombre.'),
    'Số tiền muốn gửi': ('Deposit amount', '存款金额', '預入金額', '예치 금액', 'Montant à déposer', 'Monto a depositar'),
    'Ngày gửi tiền': ('Start date', '起息日', '開始日', '시작일', 'Date de début', 'Fecha de inicio'),
    'Kỳ hạn gửi': ('Term', '存款期限', '預入期間', '예치 기간', 'Durée', 'Plazo'),
    'Lãi suất năm (%)': ('Annual interest rate (%)', '年利率 (%)', '年利率 (%)', '연 이율 (%)', 'Taux annuel (%)', 'Tasa anual (%)'),
    'Hình thức nhận lãi': ('Interest payout method', '付息方式', '利払方法', '이자 수령 방식', 'Versement des intérêts', 'Pago de intereses'),
    'Nhận lãi cuối kỳ': ('At maturity', '到期一次付息', '満期一括受取', '만기 일시 수령', 'À l’échéance', 'Al vencimiento'),
    'Nhận lãi hàng tháng': ('Monthly payout', '按月付息', '毎月受取', '매월 수령', 'Versement mensuel', 'Pago mensual'),
    'Tái tục cả gốc và lãi': ('Reinvest principal & interest', '本息自动转存', '元利自動継続', '원리금 재투자', 'Réinvestir capital et intérêts', 'Reinvertir capital e intereses'),
    'Tần suất tái đầu tư': ('Compounding frequency', '复利周期', '複利周期', '재투자 주기', 'Fréquence de capitalisation', 'Frecuencia de reinversión'),
    'Hàng tháng': ('Monthly', '每月', '毎月', '매월', 'Mensuelle', 'Mensual'),
    'Hàng quý': ('Quarterly', '每季度', '四半期ごと', '분기별', 'Trimestrielle', 'Trimestral'),
    '6 tháng một lần': ('Every 6 months', '每6个月', '半年ごと', '6개월마다', 'Semestrielle', 'Semestral'),
    'Hàng năm': ('Yearly', '每年', '毎年', '매년', 'Annuelle', 'Anual'),
    'Đã lưu sổ tiết kiệm vào danh sách!': ('Savings book saved!', '已将存单保存到列表！', '定期口座を保存しました！', '정기예금 통장이 저장되었습니다!', 'Livret enregistré !', '¡Depósito guardado!'),
    'Bảng lãi suất tham khảo': ('Reference interest rates', '参考利率表', '参考金利一覧', '참고 금리표', 'Barème des taux', 'Tasas de referencia'),
    'Lãi suất năm': ('Annual rate', '年利率', '年利率', '연 이율', 'Taux annuel', 'Tasa anual'),
    'Số tiền gửi phải lớn hơn 0.': ('Deposit amount must be greater than 0.', '存款金额必须大于 0。', '預入金額は0より大きくしてください。', '예치 금액은 0보다 커야 합니다.', 'Le montant doit être supérieur à 0.', 'El monto debe ser mayor que 0.'),
    'Tiền gốc': ('Principal', '本金', '元本', '원금', 'Capital', 'Capital'),
    'Lãi suất': ('Interest rate', '利率', '金利', '금리', 'Taux', 'Tasa'),

    # 3.2. Tiết kiệm không kỳ hạn (Wallet Style)
    'Ví tiết kiệm không kỳ hạn': ('Flexible savings wallet', '活期储蓄钱包', '普通預金ウォレット', '자유입출금 저축 지갑', 'Portefeuille épargne à vue', 'Billetera de ahorro flexible'),
    'Số dư hiện tại': ('Current balance', '当前余额', '現在残高', '현재 잔액', 'Solde actuel', 'Saldo actual'),
    'Tổng tiền đã gửi': ('Total deposited', '累计存入', '累計入金額', '총 입금액', 'Total déposé', 'Total depositado'),
    'Tổng tiền đã rút': ('Total withdrawn', '累计取出', '累計出金額', '총 출금액', 'Total retiré', 'Total retirado'),
    'Tiền lãi tích lũy': ('Accrued interest', '累计利息', '累計利息', '누적 이자', 'Intérêts cumulés', 'Interés acumulado'),
    '+ Gửi thêm tiền': ('+ Deposit money', '+ 存入资金', '+ 入金する', '+ 입금하기', '+ Déposer', '+ Depositar'),
    '− Rút tiền': ('− Withdraw money', '− 取出资金', '− 出金する', '− 출금하기', '− Retirer', '− Retirar'),
    'Thiết lập nâng cao & Lãi suất': ('Advanced settings & rates', '高级设置与利率', '詳細設定・金利', '고급 설정 및 금리', 'Paramètres avancés & taux', 'Configuración avanzada y tasas'),
    'Khởi tạo ví tiết kiệm': ('Activate savings wallet', '启用活期钱包', '普通預金を開始する', '저축 지갑 시작하기', 'Activer le portefeuille', 'Activar billetera'),
    'Ví chưa được kích hoạt mô phỏng': ('Wallet simulation not active yet', '活期钱包尚未启用模拟', '普通預金はまだ開始されていません', '아직 자유입출금 시뮬레이션이 시작되지 않았습니다', 'Portefeuille non encore activé', 'Billetera aún no activada'),
    'Nhấn nút bên dưới để khởi tạo số dư ban đầu và bắt đầu gửi/rút linh hoạt.': (
        'Click below to initialize your starting balance and begin flexible deposits or withdrawals.',
        '点击下方按钮初始化起始余额，即可随时模拟存入或取出资金。',
        '下のボタンを押して初期残高を設定すると、自由に入出金を試せます。',
        '아래 버튼을 눌러 초기 잔액을 설정하고 자유롭게 입출금을 시작하세요.',
        'Cliquez ci-dessous pour définir un solde initial et commencer.',
        'Haz clic abajo para definir tu saldo inicial y comenzar.'
    ),
    'Lãi tính theo số dư mỗi ngày (365 ngày/năm), cộng vào cuối tháng.': ('Interest accrues daily (365-day year) and is added at month end.', '按日余额计息（365天/年），月末结息。', '日次残高で計算（年365日）、月末に元本へ組入。', '일별 잔액 기준 계산(연 365일), 월말 원금 합산.', 'Intérêts calculés chaque jour (365 j/an), versés fin de mois.', 'Interés diario (365 días/año), sumado a fin de mes.'),
    'Số tiền ban đầu': ('Initial balance', '初始金额', '初期金額', '초기 금액', 'Montant initial', 'Monto inicial'),
    'Ngày bắt đầu': ('Start date', '开始日期', '開始日', '시작일', 'Date de début', 'Fecha de inicio'),
    'Thời gian mô phỏng (tháng)': ('Simulation length (months)', '模拟时长（月）', 'シミュレーション期間（月）', '시뮬레이션 기간 (개월)', 'Durée (mois)', 'Duración (meses)'),
    'Ngày giao dịch': ('Transaction date', '交易日期', '取引日', '거래일', 'Date de transaction', 'Fecha de transacción'),
    'Loại giao dịch': ('Transaction type', '交易类型', '取引種別', '거래 유형', 'Type de transaction', 'Tipo de transacción'),
    'Số tiền giao dịch': ('Transaction amount', '交易金额', '取引金額', '거래 금액', 'Montant de transaction', 'Monto de transacción'),
    'Số dư sau giao dịch': ('Balance after', '交易后余额', '取引後残高', '거래 후 잔액', 'Solde après', 'Saldo posterior'),
    'Gửi tiền': ('Deposit', '存入', '入金', '입금', 'Dépôt', 'Depósito'),
    'Rút tiền': ('Withdraw', '取出', '出金', '출금', 'Retrait', 'Retiro'),
    'Xác nhận giao dịch': ('Confirm transaction', '确认交易', '取引を確定', '거래 확인', 'Confirmer la transaction', 'Confirmar transacción'),
    'Chỉnh sửa hoặc xóa từng giao dịch': ('Edit or delete transaction', '编辑或删除单笔交易', '取引を編集・削除', '거래 수정 또는 삭제', 'Modifier ou supprimer', 'Editar o eliminar transacción'),
    'Chọn giao dịch': ('Select transaction', '选择交易', '取引を選択', '거래 선택', 'Choisir la transaction', 'Seleccionar transacción'),
    'Lưu thay đổi': ('Save changes', '保存修改', '変更を保存', '변경 저장', 'Enregistrer', 'Guardar cambios'),
    'Xóa giao dịch này': ('Delete transaction', '删除该交易', 'この取引を削除', '이 거래 삭제', 'Supprimer', 'Eliminar transacción'),
    'Đã cập nhật giao dịch.': ('Transaction updated.', '交易已更新。', '取引を更新しました。', '거래가 수정되었습니다.', 'Transaction mise à jour.', 'Transacción actualizada.'),
    'Ngày giao dịch nằm ngoài thời gian mô phỏng.': ('Transaction date is outside the simulation period.', '交易日期超出模拟时间范围。', '取引日がシミュレーション期間外です。', '거래일이 시뮬레이션 기간을 벗어났습니다.', 'Date hors période.', 'Fecha fuera del período.'),
    'Số tiền giao dịch phải lớn hơn 0.': ('Transaction amount must be greater than 0.', '交易金额必须大于 0。', '取引金額は0より大きくしてください。', '거래 금액은 0보다 커야 합니다.', 'Le montant doit être supérieur à 0.', 'El monto debe ser mayor que 0.'),
    'Đã thêm:': ('Added:', '已添加：', '追加しました：', '추가됨:', 'Ajouté :', 'Añadido:'),
    'Số tiền rút vượt quá số dư vào ngày': ('Withdrawal exceeds balance on', '取款金额超过当日余额：', '出金額が残高を超えています：', '출금액이 잔액을 초과했습니다:', 'Retrait supérieur au solde le', 'El retiro supera el saldo el'),
    'Ngày': ('Date', '日期', '日付', '날짜', 'Date', 'Fecha'),
    'Xóa toàn bộ giao dịch': ('Delete all transactions', '清空所有交易', 'すべての取引を削除', '모든 거래 삭제', 'Tout supprimer', 'Eliminar todas'),
    'Điều chỉnh lãi suất': ('Rate changes', '利率调整', '金利変更', '금리 변경', 'Changements de taux', 'Cambios de tasa'),
    'Ngày bắt đầu áp dụng': ('Effective from', '生效日期', '適用開始日', '적용 시작일', 'Date d’effet', 'Fecha de vigencia'),
    'Lãi suất mới (%/năm)': ('New rate (%/year)', '新利率 (%/年)', '新利率 (%/年)', '새 금리 (%/년)', 'Nouveau taux (%/an)', 'Nueva tasa (%/año)'),
    'Thêm thay đổi lãi suất': ('Add rate change', '添加利率变更', '金利変更を追加', '금리 변경 추가', 'Ajouter changement', 'Añadir cambio de tasa'),
    'Ngày áp dụng nằm ngoài thời gian mô phỏng.': ('Effective date is outside simulation period.', '生效日期超出模拟时间范围。', '適用日がシミュレーション期間外です。', '적용일이 시뮬레이션 기간을 벗어났습니다.', 'Date hors simulation.', 'Fecha fuera del período.'),
    'Đã thêm thay đổi lãi suất.': ('Rate change added.', '已添加利率变更。', '金利変更を追加しました。', '금리 변경이 추가되었습니다.', 'Changement ajouté.', 'Cambio añadido.'),
    'Ngày hiệu lực': ('Effective date', '生效日期', '適用日', '적용일', 'Date d’effet', 'Fecha de vigencia'),
    'Lãi suất mới': ('New rate', '新利率', '新利率', '새 금리', 'Nouveau taux', 'Nueva tasa'),
    'Xóa toàn bộ thay đổi lãi suất': ('Delete all rate changes', '清空利率变更', '金利変更をすべて削除', '모든 금리 변경 삭제', 'Supprimer changements', 'Eliminar cambios'),
    'Cập nhật tính toán ví': ('Update wallet calculation', '更新钱包计算', '計算を更新', '계산 업데이트', 'Recalculer', 'Recalcular'),
    'Thông số đã thay đổi. Vui lòng tính toán lại để cập nhật kết quả.': ('Parameters changed. Please recalculate to update.', '参数已更改，请重新计算以更新结果。', '条件が変更されました。再計算してください。', '조건이 변경되었습니다. 다시 계산해 주세요.', 'Paramètres modifiés. Veuillez recalculer.', 'Parámetros modificados. Vuelve a calcular.'),
    'giao dịch đang nằm ngoài thời gian mô phỏng mới và sẽ không được tính.': ('transaction(s) are outside the new period and will be excluded.', '笔交易超出新时间范围，将不参与计算。', '件の取引が新しい期間外のため除外されます。', '건의 거래가 새 기간 밖에 있어 제외됩니다.', 'transaction(s) hors période seront ignorées.', 'transacción(es) fuera del período serán excluidas.'),
    'Biểu đồ biến động số dư': ('Balance trend', '余额变动趋势', '残高推移グラフ', '잔액 변동 추이', 'Évolution du solde', 'Tendencia de saldo'),
    'Số dư': ('Balance', '余额', '残高', '잔액', 'Solde', 'Saldo'),
    'Bảng tổng hợp lãi theo tháng': ('Monthly interest summary', '按月汇总表', '月別サマリー', '월별 요약표', 'Résumé mensuel', 'Resumen mensual'),
    'Xem chi tiết từng ngày': ('Daily breakdown', '每日明细', '日別明細', '일별 상세', 'Détails quotidiens', 'Detalles diarios'),
    'Tháng': ('Month', '月份', '月', '월', 'Mois', 'Mes'),
    'Tiền gửi': ('Deposits', '存入', '入金', '입금', 'Dépôts', 'Depósitos'),
    'Tiền rút': ('Withdrawals', '取出', '出金', '출금', 'Retraits', 'Retiros'),
    'Lãi phát sinh': ('Interest accrued', '产生利息', '発生利息', '발생 이자', 'Intérêts courus', 'Interés devengado'),
    'Lãi đã cộng': ('Interest added', '已结利息', '組入利息', '합산 이자', 'Intérêts capitalisés', 'Interés sumado'),
    'Số dư cuối tháng': ('Month-end balance', '月末余额', '月末残高', '월말 잔액', 'Solde fin de mois', 'Saldo fin de mes'),
    'Số dư đầu ngày': ('Opening balance', '日初余额', '期首残高', '일초 잔액', 'Solde initial', 'Saldo inicial'),
    'Lãi trong ngày': ('Daily interest', '当日利息', '日次利息', '일일 이자', 'Intérêt du jour', 'Interés diario'),
    'Lãi được cộng': ('Interest added', '入账利息', '加算利息', '가산 이자', 'Intérêt ajouté', 'Interés añadido'),
    'Số dư cuối ngày': ('Closing balance', '日终余额', '期末残高', '일말 잔액', 'Solde final', 'Saldo final'),

    # 3.3. Tiết kiệm tích lũy (DCA)
    'Tên sổ tích lũy': ('Recurring book name', '定投存单名称', '積立口座名', '적금 통장 이름', 'Nom du livret', 'Nombre de la cuenta'),
    'Số tiền góp ban đầu': ('Initial contribution', '初始投入金额', '初回預入額', '초기 납입금', 'Versement initial', 'Aporte inicial'),
    'Số tiền góp định kỳ mỗi tháng': ('Monthly contribution', '每月定投金额', '毎月の積立額', '월 정기 납입액', 'Versement mensuel', 'Aporte mensual'),
    'Thời gian tiết kiệm': ('Saving duration', '储蓄时长', '積立期間', '저축 기간', 'Durée d’épargne', 'Duración'),
    'Thời điểm góp tiền': ('Contribution timing', '存入时间', '積立タイミング', '납입 시점', 'Moment du versement', 'Momento del aporte'),
    'Góp đầu tháng': ('Start of month', '月初存入', '月初に積立', '월초 납입', 'Début de mois', 'Inicio de mes'),
    'Góp cuối tháng': ('End of month', '月末存入', '月末に積立', '월말 납입', 'Fin de mois', 'Fin de mes'),
    'Tổng vốn đã góp': ('Total contributed', '累计投入本金', '積立元本合計', '총 납입 원금', 'Total versé', 'Total aportado'),
    'Số dư cuối kỳ': ('Ending balance', '期末余额', '満期残高', '만기 잔액', 'Solde final', 'Saldo final'),
    'Biểu đồ tăng trưởng tài sản': ('Asset growth chart', '资产增长图', '資産推移グラフ', '자산 성장 차트', 'Croissance du capital', 'Crecimiento del ahorro'),
    'Vốn góp lũy kế': ('Cumulative capital', '累计本金', '累計元本', '누적 원금', 'Capital cumulé', 'Capital acumulado'),
    'Lãi lũy kế': ('Cumulative interest', '累计利息', '累計利息', '누적 이자', 'Intérêts cumulés', 'Interés acumulado'),
    'Cách tính lãi tích lũy': ('How this works', '计息说明', '計算方法について', '이자 계산 안내', 'Comment c’est calculé', 'Cómo se calcula'),
    'Giải thích tích lũy': ('Each monthly contribution is added to your balance and earns interest based on actual days / 365. Contributing at the start of the month earns slightly more interest because each deposit works for an extra month.', '每月存入的资金会加入余额并按实际天数/365计息。选择月初存入会比月末存入多赚取当月利息。', '毎月の積立額が残高に加わり実日数/365で複利計算されます。月初に積み立てるとその月の利息も得られるため有利です。', '매월 납입액이 잔액에 더해져 실제 일수/365 기준으로 복리 계산됩니다. 월초 납입 시 해당 월 이자도 함께 발생합니다.', 'Chaque versement mensuel génère des intérêts sur base réelle/365. Verser en début de mois rapporte un mois d’intérêt supplémentaire.', 'Cada aporte mensual genera interés real/365. Aportar a inicio de mes rinde un mes extra de interés.'),
    'Lưu sổ tiết kiệm tích lũy': ('Save recurring savings', '保存零存整取存单', '積立口座を保存', '정기적금 저장', 'Enregistrer le livret', 'Guardar ahorro recurrente'),
    'Đã lưu sổ tích lũy vào danh sách!': ('Recurring book saved!', '定投存单已保存！', '積立口座を保存しました！', '적금 통장이 저장되었습니다!', 'Livret enregistré !', '¡Cuenta guardada!'),
    'Số tiền khởi điểm hoặc khoản góp hàng tháng phải lớn hơn 0.': ('Initial or monthly contribution must be greater than 0.', '初始金额或每月存入额必须大于 0。', '初回額または毎月の積立額は0より大きくしてください。', '초기 납입금 또는 월 납입액은 0보다 커야 합니다.', 'Le versement initial ou mensuel doit dépasser 0.', 'El aporte inicial o mensual debe ser mayor que 0.'),
    'Lịch gửi góp chi tiết': ('Monthly contribution schedule', '每月缴款明细', '月別積立明細', '월별 적립 내역', 'Calendrier des versements', 'Cronograma de aportes'),

    # 3.4. Kế hoạch tài chính (Mục tiêu + Tính tiền góp + CD Ladder)
    'Mục tiêu tiết kiệm': ('Savings goals', '储蓄目标', '貯蓄目標', '저축 목표', 'Objectifs d’épargne', 'Metas de ahorro'),
    'Tiết kiệm bậc thang (CD Ladder)': ('CD Ladder Strategy', '阶梯存款 (CD Ladder)', 'ラダー戦略 (CD Ladder)', '예금 사다리 (CD Ladder)', 'Épargne en escalier (CD Ladder)', 'Escalera (CD Ladder)'),
    '+ Tạo mục tiêu': ('+ Create goal', '+ 创建目标', '+ 目標を作成', '+ 목표 만들기', '+ Créer un objectif', '+ Crear meta'),
    'Đóng biểu mẫu': ('Close form', '关闭表单', 'フォームを閉じる', '양식 닫기', 'Fermer', 'Cerrar formulario'),
    'Tên mục tiêu': ('Goal name', '目标名称', '目標名', '목표 이름', 'Nom de l’objectif', 'Nombre de la meta'),
    'Ví dụ: Quỹ mua xe, Du lịch': ('e.g. Emergency Fund, Travel', '例如：购车基金、旅游', '例：旅行資金、緊急資金', '예: 비상금, 여행 자금', 'Ex. : Voyage, Fonds d’urgence', 'Ej.: Fondo de viaje'),
    'Vui lòng nhập tên mục tiêu.': ('Please enter a goal name.', '请输入目标名称。', '目標名を入力してください。', '목표 이름을 입력하세요.', 'Saisissez un nom.', 'Ingresa un nombre.'),
    'Số tiền mục tiêu': ('Target amount', '目标金额', '目標金額', '목표 금액', 'Montant cible', 'Monto objetivo'),
    'Số tiền hiện có': ('Current saved', '当前已有', '現在残高', '현재 보유액', 'Déjà épargné', 'Ahorro actual'),
    'Tiết kiệm mỗi tháng': ('Monthly saving', '每月储蓄', '毎月の積立額', '매월 저축액', 'Épargne mensuelle', 'Ahorro mensual'),
    'Lợi suất kỳ vọng (%/năm)': ('Expected return (%/year)', '预期年化收益率 (%)', '想定利回り (%/年)', '예상 수익률 (%/년)', 'Rendement attendu (%/an)', 'Rendimiento esperado (%/año)'),
    'Lưu mục tiêu tiết kiệm': ('Save savings goal', '保存储蓄目标', '貯蓄目標を保存', '저축 목표 저장', 'Enregistrer l’objectif', 'Guardar meta'),
    'Đã thêm mục tiêu tiết kiệm!': ('Savings goal added!', '已添加储蓄目标！', '貯蓄目標を追加しました！', '저축 목표가 추가되었습니다!', 'Objectif ajouté !', '¡Meta añadida!'),
    'Đã cập nhật mục tiêu tiết kiệm!': ('Savings goal updated!', '储蓄目标已更新！', '貯蓄目標を更新しました！', '저축 목표가 수정되었습니다!', 'Objectif mis à jour !', '¡Meta actualizada!'),
    'Mục tiêu phải lớn hơn 0.': ('Target must be greater than 0.', '目标金额必须大于 0。', '目標金額は0より大きくしてください。', '목표 금액은 0보다 커야 합니다.', 'L’objectif doit être supérieur à 0.', 'La meta debe ser mayor que 0.'),
    'Chưa có mục tiêu tiết kiệm nào.': ('No savings goals yet.', '暂无储蓄目标。', '貯蓄目標はまだありません。', '등록된 저축 목표가 없습니다.', 'Aucun objectif enregistré.', 'Sin metas todavía.'),
    'Số tiền còn thiếu': ('Remaining needed', '仍需储蓄', '不足額', '부족 금액', 'Reste à épargner', 'Falta ahorrar'),
    'Hoàn thành': ('Completed', '完成度', '達成率', '달성률', 'Complété', 'Completado'),
    'Thời gian dự kiến': ('Estimated time', '预计时间', '予想期間', '예상 기간', 'Durée estimée', 'Tiempo estimado'),
    'Đã đạt mục tiêu': ('Goal reached', '已达成目标', '目標達成', '목표 달성', 'Objectif atteint', 'Meta alcanzada'),
    'Đang tích lũy': ('In progress', '积累中', '積立中', '진행 중', 'En cours', 'En progreso'),
    'Nạp thêm nhanh vào mục tiêu': ('Quick top-up to goal', '快速追加存款', '目標にクイック入金', '목표에 빠르게 추가 납입', 'Versement rapide', 'Aporte rápido'),
    'Chọn mục tiêu': ('Select goal', '选择目标', '目標を選択', '목표 선택', 'Choisir l’objectif', 'Seleccionar meta'),
    'Số tiền nạp thêm': ('Top-up amount', '追加金额', '追加入金額', '추가 납입액', 'Montant à ajouter', 'Monto a añadir'),
    '+ Nạp thêm vào mục tiêu': ('+ Top up goal', '+ 追加存入', '+ 目標に追加', '+ 목표에 추가 납입', '+ Ajouter', '+ Añadir'),
    'Đã nạp thêm vào mục tiêu!': ('Top-up added to goal!', '已成功追加至目标！', '目標に追加しました！', '목표에 추가되었습니다!', 'Versement ajouté !', '¡Aporte añadido!'),
    'Chỉnh sửa hoặc xem kế hoạch chi tiết': ('Edit goal or view monthly plan', '编辑目标或查看月度计划', '目標の編集・月別計画を見る', '목표 수정 및 상세 계획', 'Modifier ou voir le plan', 'Editar o ver plan detallado'),
    'Cập nhật mục tiêu': ('Update goal', '更新目标', '目標を更新', '목표 업데이트', 'Mettre à jour', 'Actualizar meta'),
    'Xóa mục tiêu này': ('Delete goal', '删除目标', 'この目標を削除', '목표 삭제', 'Supprimer', 'Eliminar meta'),
    'Tính toán số tiền cần góp mỗi tháng': ('Calculate required monthly saving', '计算每月所需存入额', '毎月の必要積立額を計算', '매월 필요한 저축액 계산', 'Calculer l’épargne mensuelle requise', 'Calcular aporte mensual necesario'),
    'Thời hạn mong muốn (tháng)': ('Desired timeline (months)', '期望达成时长（月）', '目標達成までの期間（月）', '희망 달성 기간 (개월)', 'Délai souhaité (mois)', 'Plazo deseado (meses)'),
    'Số tiền cần góp mỗi tháng': ('Required monthly saving', '每月需存入', '毎月の必要積立額', '매월 필요 저축액', 'Versement mensuel requis', 'Aporte mensual requerido'),
    'Lưu nhanh thành mục tiêu': ('Save as a new goal', '一键保存为新目标', '新しい目標として保存', '새 목표로 바로 저장', 'Enregistrer comme objectif', 'Guardar como meta'),
    'Giả định mục tiêu': ('Assumptions: fixed monthly contribution and expected return, compounded monthly (annual rate / 12).', '假设：每月存入额和预期收益率固定，按月复利（年利率/12）。', '前提：毎月の積立額と利回りは一定、月次複利（年利/12）。', '가정: 월 납입액과 수익률 고정, 월 복리(연 이율/12).', 'Hypothèses : versement et rendement fixes, capitalisation mensuelle.', 'Supuestos: aporte y rendimiento fijos, capitalización mensual.'),
    'Mục tiêu': ('Target', '目标', '目標', '목표', 'Objectif', 'Meta'),
    'Kế hoạch từng tháng': ('Monthly plan', '每月计划', '月別計画', '월별 계획', 'Plan mensuel', 'Plan mensual'),
    'Tiền góp': ('Contribution', '存入额', '積立額', '납입액', 'Versement', 'Aporte'),
    'Tổng số dư': ('Total balance', '总余额', '総残高', '총 잔액', 'Solde total', 'Saldo total'),
    'Dự kiến tích lũy': ('Projected savings', '预计累计', '予想積立額', '예상 누적액', 'Épargne prévue', 'Ahorro proyectado'),
    'Bạn đã đạt mục tiêu tiết kiệm!': ('You have reached this goal!', '您已达成目标！', '目標を達成しました！', '목표를 달성했습니다!', 'Objectif atteint !', '¡Meta alcanzada!'),
    'Chưa thể đạt mục tiêu với kế hoạch này.': ('This plan cannot reach the goal.', '按当前计划无法达成目标。', 'この計画では目標に到達できません。', '현재 계획으로는 달성할 수 없습니다.', 'Impossible d’atteindre l’objectif ainsi.', 'Este plan no alcanza la meta.'),
    'Dự kiến đạt mục tiêu sau': ('Estimated to reach goal in', '预计达成需要', '達成までの目安：', '예상 달성 기간:', 'Objectif atteint dans', 'Alcanzada en'),

    # CD Ladder
    'Giải thích bậc thang kỳ hạn': ('Split your capital across multiple staggered terms to enjoy higher long-term rates while keeping periodic liquidity.', '将资金分散到多个不同期限的存单中，既享受高利率又定期获得流动性。', '資金を複数満期に分散し、高金利と定期的な流動性を両立する戦略です。', '자금을 여러 만기로 분산해 고금리와 정기 유동성을 동시에 확보합니다.', 'Répartissez votre capital sur plusieurs durées pour allier taux élevés et liquidité.', 'Divide tu capital en plazos escalonados para combinar buenas tasas y liquidez.'),
    'Tổng vốn phân bổ': ('Total capital to allocate', '拟分配总资金', '配分総資金', '배분할 총 자금', 'Capital à répartir', 'Capital a distribuir'),
    'Chọn các kỳ hạn trong bậc thang (tối thiểu 2)': ('Select ladder terms (minimum 2)', '选择阶梯期限（至少2项）', 'ラダー期間を選択（2つ以上）', '만기 기간 선택 (최소 2개)', 'Choisir les durées (min. 2)', 'Elegir plazos (mín. 2)'),
    'Vui lòng chọn ít nhất 2 kỳ hạn để tạo bậc thang.': ('Select at least 2 terms to build a ladder.', '请至少选择 2 个期限。', '2つ以上の期間を選択してください。', '최소 2개 기간을 선택하세요.', 'Sélectionnez au moins 2 durées.', 'Selecciona al menos 2 plazos.'),
    'Lãi suất TB gia quyền': ('Weighted avg. rate', '加权平均利率', '加重平均金利', '가중 평균 금리', 'Taux moyen pondéré', 'Tasa media ponderada'),
    'Số bậc kỳ hạn': ('Number of rungs', '阶梯数量', '分割本数', '단계 수', 'Nombre de paliers', 'Escalones'),
    'Chênh lệch lãi suất so với kỳ hạn ngắn nhất': ('Rate boost vs shortest term', '较最短期限提升', '最短期間比の上乗せ', '최단 만기 대비 우위', 'Gain vs court terme', 'Mejora vs plazo corto'),
    'Phân bổ chi tiết từng bậc': ('Ladder allocation', '各阶梯分配明细', '各ステップの配分', '단계별 배분', 'Répartition par palier', 'Distribución por escalón'),
    'Bậc': ('Rung', '阶梯', 'ステップ', '단계', 'Palier', 'Escalón'),
    'Tạo toàn bộ sổ bậc thang vào danh mục': ('Add all ladder books to portfolio', '一键加入全部阶梯存单', 'すべてのラダー口座を追加', '모든 사다리 통장 추가', 'Ajouter tous ces livrets', 'Añadir todos los depósitos'),
    'Đã tạo toàn bộ sổ bậc thang vào danh sách sổ có kỳ hạn!': ('All ladder books added to portfolio!', '已添加全部阶梯存单！', 'すべてのラダー口座を追加しました！', '모든 사다리 통장이 추가되었습니다!', 'Livrets en escalier ajoutés !', '¡Depósitos añadidos!'),
    'Bậc thang': ('Ladder', '阶梯', 'ラダー', '사다리', 'Escalier', 'Escalera'),

    # Theo dõi (Lịch đáo hạn, Danh sách sổ, Giao dịch)
    'Lịch đáo hạn': ('Maturity schedule', '到期日历', '満期予定', '만기 일정', 'Échéancier', 'Vencimientos'),
    'Danh sách sổ tiết kiệm': ('Savings books', '存单列表', '預金口座一覧', '예금 통장 목록', 'Mes livrets', 'Mis depósitos'),
    'Lịch sử giao dịch': ('Transaction history', '交易记录', '取引履歴', '거래 내역', 'Transactions', 'Transacciones'),
    'Lọc theo trạng thái': ('Filter by status', '按状态筛选', 'ステータス絞り込み', '상태 필터', 'Filtrer par statut', 'Filtrar por estado'),
    'Số ngày còn lại': ('Days remaining', '剩余天数', '残日数', '남은 일수', 'Jours restants', 'Días restantes'),
    'Dòng tiền đáo hạn theo tháng': ('Expected maturity payouts by month', '按月到期回款', '月別の満期受取予定', '월별 만기 수령 예정액', 'Échéances par mois', 'Vencimientos por mes'),
    'Tháng đáo hạn': ('Maturity month', '到期月份', '満期月', '만기 월', 'Mois d’échéance', 'Mes de vencimiento'),
    'Không có sổ nào phù hợp bộ lọc.': ('No books match this filter.', '没有符合条件的存单。', '該当する口座はありません。', '조건에 맞는 통장이 없습니다.', 'Aucun livret correspondant.', 'Ningún depósito coincide.'),
    'Loại sản phẩm': ('Product type', '产品类型', '商品種別', '상품 유형', 'Type de produit', 'Tipo de producto'),
    'Đang hoạt động': ('Active', '进行中', '運用中', '진행 중', 'Actif', 'Activo'),
    'Sắp đáo hạn': ('Maturing soon', '即将到期', '満期ま近', '만기 임박', 'Échéance proche', 'Próximo a vencer'),
    'Đã đáo hạn': ('Matured', '已到期', '満期済', '만기 완료', 'Échu', 'Vencido'),
    'Tất cả': ('All', '全部', 'すべて', '전체', 'Tous', 'Todos'),
    'Còn lại': ('Remaining', '剩余', '残り', '남음', 'Restant', 'Restante'),
    'Nhận khi đáo hạn': ('Paid at maturity', '到期实得', '満期受取額', '만기 수령액', 'Reçu à l’échéance', 'Recibido al vencimiento'),
    'Trạng thái': ('Status', '状态', 'ステータス', '상태', 'Statut', 'Estado'),
    'Quản lý sổ có kỳ hạn': ('Term deposit books', '定期存单管理', '定期預金口座', '정기예금 통장', 'Livrets à terme', 'Depósitos a plazo'),
    'Quản lý sổ tích lũy': ('Recurring savings books', '定投存单管理', '積立預金口座', '정기적금 통장', 'Livrets programmés', 'Cuentas recurrentes'),
    'Chưa có sổ tiết kiệm nào được lưu.': ('No savings books saved yet.', '尚未保存任何存单。', '保存された口座はまだありません。', '저장된 통장이 없습니다.', 'Aucun livret enregistré.', 'No hay depósitos guardados.'),
    'Chọn sổ để xem chi tiết, chỉnh sửa hoặc rút trước hạn': ('Select a book to inspect, edit or simulate early withdrawal', '选择存单查看详情、编辑或模拟提前支取', '詳細・編集・中途解約する口座を選択', '상세, 수정 또는 중도해지할 통장 선택', 'Sélectionner un livret', 'Seleccionar un depósito'),
    'Chọn sổ tích lũy để xem hoặc chỉnh sửa': ('Select a recurring book to inspect or edit', '选择定投存单查看或编辑', '詳細・編集する積立口座を選択', '상세 또는 수정할 적금 선택', 'Sélectionner un livret programmé', 'Seleccionar cuenta recurrente'),
    'Chỉnh sửa sổ đang chọn': ('Edit selected book', '编辑所选存单', '選択した口座を編集', '선택한 통장 수정', 'Modifier ce livret', 'Editar depósito'),
    'Cập nhật sổ tiết kiệm': ('Update savings book', '更新存单', '口座を更新', '통장 업데이트', 'Mettre à jour', 'Actualizar depósito'),
    'Cập nhật sổ tích lũy': ('Update recurring book', '更新定投存单', '積立口座を更新', '적금 업데이트', 'Mettre à jour', 'Actualizar cuenta'),
    'Đã cập nhật sổ tiết kiệm!': ('Savings book updated!', '存单已更新！', '口座を更新しました！', '통장이 수정되었습니다!', 'Livret mis à jour !', '¡Depósito actualizado!'),
    'Đã cập nhật sổ tích lũy!': ('Recurring book updated!', '定投存单已更新！', '積立口座を更新しました！', '적금이 수정되었습니다!', 'Livret mis à jour !', '¡Cuenta actualizada!'),
    'Xóa sổ đang chọn': ('Delete selected book', '删除所选存单', '選択した口座を削除', '선택한 통장 삭제', 'Supprimer ce livret', 'Eliminar depósito'),
    'Đã xóa sổ tiết kiệm.': ('Savings book deleted.', '已删除存单。', '口座を削除しました。', '통장이 삭제되었습니다.', 'Livret supprimé.', 'Depósito eliminado.'),
    'Lịch tính lãi chi tiết': ('Detailed interest schedule', '计息明细表', '利息明細', '이자 상세 내역', 'Calendrier des intérêts', 'Detalle de intereses'),
    'Kỳ': ('Period', '期数', '回', '회차', 'Période', 'Período'),
    'Từ ngày': ('From', '起始日', '開始日', '시작일', 'Du', 'Desde'),
    'Đến ngày': ('To', '结束日', '終了日', '종료일', 'Au', 'Hasta'),
    'Số ngày': ('Days', '天数', '日数', '일수', 'Jours', 'Días'),
    'Số dư đầu kỳ': ('Opening balance', '期初余额', '期首残高', '기초 잔액', 'Solde initial', 'Saldo inicial'),
    'Tiền lãi': ('Interest', '利息', '利息', '이자', 'Intérêts', 'Interés'),
    'Lãi đã trả': ('Interest paid', '已付利息', '支払済利息', '지급된 이자', 'Intérêts versés', 'Interés pagado'),
    'Mô phỏng rút tiền trước hạn': ('Early withdrawal simulation', '提前支取模拟', '中途解約シミュレーション', '중도 해지 시뮬레이션', 'Simulation retrait anticipé', 'Simulación de retiro anticipado'),
    'Ngày muốn rút tiền': ('Withdrawal date', '支取日期', '解約予定日', '해지 예정일', 'Date de retrait', 'Fecha de retiro'),
    'Lãi suất ban đầu': ('Original rate', '原定利率', '当初金利', '원래 금리', 'Taux initial', 'Tasa original'),
    'Lãi suất rút trước hạn (%/năm)': ('Early withdrawal rate (%/year)', '提前支取利率 (%/年)', '中途解約利率 (%/年)', '중도 해지 금리 (%/년)', 'Taux anticipé (%/an)', 'Tasa anticipada (%/año)'),
    'Số ngày đã gửi': ('Days held', '已存天数', '預入日数', '예치 일수', 'Jours écoulés', 'Días transcurridos'),
    'Lãi rút trước hạn': ('Early withdrawal interest', '提前支取利息', '中途解約利息', '중도 해지 이자', 'Intérêts anticipés', 'Interés anticipado'),
    'Lãi bị giảm so với lãi gốc': ('Interest lost vs original rate', '较原利率损失利息', '当初金利比の減少額', '원래 금리 대비 손실', 'Manque à gagner', 'Interés perdido'),
    'Tổng tiền nhận lại': ('Total payout on withdrawal', '实得总额', '解約時受取総額', '중도 해지 수령액', 'Total perçu', 'Total a recibir'),
    'Giải thích rút trước hạn': ('Withdrawing early recalculates interest at the lower early-withdrawal rate for actual days held.', '提前支取按实际天数以较低的活期利率重新计息。', '中途解約すると、実預入日数に対し低い中途解約利率が適用されます。', '중도 해지 시 실제 예치 일수에 낮은 중도 해지 금리가 적용됩니다.', 'Un retrait anticipé applique un taux réduit sur les jours écoulés.', 'El retiro anticipado recalcula intereses a una tasa menor.'),
    'Lưu ý nhận lãi hàng tháng khi rút sớm': ('Note: For monthly payouts, excess interest already paid is typically deducted from principal.', '注意：按月付息存单提前支取时，银行通常会从本金扣除多付利息。', '注意：毎月利払の場合、既払利息の差額が元本から控除されます。', '참고: 매월 이자 수령 상품은 기지급 이자 차액이 원금에서 차감됩니다.', 'Note : l’excédent d’intérêts déjà versés peut être déduit du capital.', 'Nota: el exceso de intereses ya pagados suele descontarse del capital.'),

    # Phân tích (So sánh, Lãi kép, Lạm phát, Báo cáo, Ngoại tệ)
    'So sánh sản phẩm': ('Compare products', '产品对比', '商品比較', '상품 비교', 'Comparer produits', 'Comparar productos'),
    'Tính lãi kép': ('Compound interest', '复利计算', '複利計算', '복리 계산', 'Intérêts composés', 'Interés compuesto'),
    'Lạm phát & Sức mua': ('Inflation & Power', '通胀与购买力', 'インフレと購買力', '물가와 구매력', 'Inflation & Pouvoir', 'Inflación y poder'),
    'Báo cáo tài chính': ('Financial report', '财务报表', '財務レポート', '재무 보고서', 'Rapport financier', 'Informe financiero'),
    'Quy đổi ngoại tệ': ('Currency converter', '货币换算', '通貨換算', '환율 계산', 'Devises', 'Divisas'),
    'Số tiền đầu tư': ('Investment amount', '投资金额', '投資金額', '투자 금액', 'Montant investi', 'Monto a invertir'),
    'Thời gian gửi': ('Duration', '存款时长', '預入期間', '예치 기간', 'Durée', 'Duración'),
    'Lãi suất có kỳ hạn (%/năm)': ('Term rate (%/year)', '定期利率 (%/年)', '定期金利 (%/年)', '정기예금 금리 (%/년)', 'Taux à terme (%/an)', 'Tasa plazo fijo (%/año)'),
    'Lãi suất không kỳ hạn (%/năm)': ('Demand rate (%/year)', '活期利率 (%/年)', '普通金利 (%/年)', '자유입출금 금리 (%/년)', 'Taux à vue (%/an)', 'Tasa a la vista (%/año)'),
    'So sánh hai sản phẩm': ('Compare products', '对比两款产品', '2つの商品を比較', '두 상품 비교', 'Comparer', 'Comparar'),
    'Sản phẩm': ('Product', '产品', '商品', '상품', 'Produit', 'Producto'),
    'Tổng giá trị': ('Total value', '总价值', '合計額', '총액', 'Valeur totale', 'Valor total'),
    'Gửi có kỳ hạn cao hơn': ('Term deposit earns more by', '定期存款多赚：', '定期預金が上回る差額：', '정기예금이 더 높음:', 'Le dépôt à terme rapporte plus de', 'El plazo fijo gana más por'),
    'Gửi không kỳ hạn cao hơn': ('Demand deposit earns more by', '活期存款多赚：', '普通預金が上回る差額：', '자유입출금이 더 높음:', 'Le dépôt à vue rapporte plus de', 'A la vista gana más por'),
    'Hai phương án có giá trị tương đương.': ('Both options have the same value.', '两种方案最终价值相同。', '両方の選択肢は同額です。', '두 옵션의 가치가 동일합니다.', 'Les deux options sont équivalentes.', 'Ambas opciones son equivalentes.'),
    'Biểu đồ so sánh tổng giá trị nhận được': ('Total value comparison', '总收益对比图', '総受取額の比較', '총 수령액 비교', 'Comparaison valeur totale', 'Comparación de valor'),
    'Số tiền gốc': ('Principal amount', '本金金额', '元本金額', '원금 금액', 'Capital', 'Monto principal'),
    'Thời gian đầu tư (năm)': ('Investment period (years)', '投资年限（年）', '投資期間（年）', '투자 기간 (년)', 'Durée (années)', 'Período (años)'),
    'Tần suất nhập lãi': ('Compounding frequency', '复利频率', '複利頻度', '복리 주기', 'Capitalisation', 'Capitalización'),
    'Tiền lãi đơn': ('Simple interest', '单利利息', '単利利息', '단리 이자', 'Intérêts simples', 'Interés simple'),
    'Tiền lãi kép': ('Compound interest', '复利利息', '複利利息', '복리 이자', 'Intérêts composés', 'Interés compuesto'),
    'Chênh lệch': ('Difference', '差额', '差額', '차액', 'Différence', 'Diferencia'),
    'Tăng trưởng Lãi đơn vs Lãi kép theo thời gian': ('Simple vs Compound growth', '单利与复利增长趋势', '単利と複利の推移', '단리 vs 복리 성장 추이', 'Évolution simples vs composés', 'Simple vs Compuesto'),
    'Lãi đơn': ('Simple interest', '单利', '単利', '단리', 'Intérêts simples', 'Interés simple'),
    'Lãi kép': ('Compound interest', '复利', '複利', '복리', 'Intérêts composés', 'Interés compuesto'),
    'Năm': ('Year', '年', '年', '년', 'Année', 'Año'),
    'Lãi suất danh nghĩa (%/năm)': ('Nominal rate (%/year)', '名义年利率 (%)', '名目年利率 (%)', '명목 연 이율 (%)', 'Taux nominal (%/an)', 'Tasa nominal (%/año)'),
    'Tỷ lệ lạm phát dự kiến (%/năm)': ('Expected inflation (%/year)', '预期年通胀率 (%)', '予想インフレ率 (%/年)', '예상 물가상승률 (%/년)', 'Inflation prévue (%/an)', 'Inflación esperada (%/año)'),
    'Lãi suất thực (Fisher)': ('Real interest rate (Fisher)', '实际利率 (费雪公式)', '実質金利 (フィッシャー式)', '실질 금리 (피셔 공식)', 'Taux réel (Fisher)', 'Tasa real (Fisher)'),
    'Giá trị danh nghĩa': ('Nominal value', '名义终值', '名目価値', '명목 가치', 'Valeur nominale', 'Valor nominal'),
    'Sức mua thực tế (quy đổi hiện tại)': ('Real purchasing power (today)', '实际购买力（现值）', '実質購買力（現在価値）', '실질 구매력 (현재 가치)', 'Pouvoir d’achat réel', 'Poder adquisitivo real'),
    'Sức mua quy đổi hiện tại': ('Real purchasing power', '实际购买力', '実質購買力', '실질 구매력', 'Pouvoir d’achat réel', 'Poder adquisitivo real'),
    'Giá trị bị lạm phát bào mòn': ('Eroded by inflation', '通胀侵蚀价值', 'インフレ目減り額', '물가 손실 가치', 'Érosion par l’inflation', 'Erosión por inflación'),
    'Lãi thực nhận sau lạm phát': ('Net real gain', '扣除通胀后实际收益', '実質利益', '실질 수익', 'Gain réel net', 'Ganancia real neta'),
    'Lãi suất thực dương': ('Positive real rate', '实际利率为正', '実質金利プラス', '실질 금리 플러스', 'Taux réel positif', 'Tasa real positiva'),
    'Lãi suất thực âm': ('Negative real rate', '实际利率为负', '実質金利マイナス', '실질 금리 마이너스', 'Taux réel négatif', 'Tasa real negativa'),
    'Cảnh báo lãi suất thực âm': ('Nominal rate is below inflation: purchasing power declines over time.', '名义利率低于通胀率：实际购买力随时间缩水。', '名目金利がインフレ率を下回り、実質購買力が低下します。', '명목 금리가 물가상승률보다 낮아 실질 구매력이 감소합니다.', 'Le taux nominal est inférieur à l’inflation.', 'La tasa nominal es inferior a la inflación.'),
    'Giải thích lãi suất thực dương': ('Nominal rate outpaces inflation, growing real purchasing power.', '名义利率高于通胀率，有助于提升实际购买力。', '名目金利がインフレ率を上回り実質購買力が増えます。', '명목 금리가 물가상승률을 상회해 구매력을 지킵니다.', 'Le taux nominal dépasse l’inflation.', 'La tasa nominal supera la inflación.'),
    'Biểu đồ Giá trị danh nghĩa vs Sức mua thực tế': ('Nominal vs Real Purchasing Power', '名义终值 vs 实际购买力', '名目価値 vs 実質購買力', '명목 가치 vs 실질 구매력', 'Valeur nominale vs Pouvoir réel', 'Valor nominal vs Poder real'),
    'ước tính theo lạm phát': ('at assumed inflation', '按通胀率估算', '想定インフレ率基準', '예상 물가 기준', 'selon inflation', 'según inflación'),
    'Biểu đồ phân tích tài sản': ('Asset analytics charts', '资产分析图表', '資産分析チャート', '자산 분석 차트', 'Graphiques d’analyse', 'Gráficos de análisis'),
    'So sánh các hình thức tiết kiệm': ('Comparison by product type', '按储蓄类型对比', '預金タイプ別の比較', '유형별 비교', 'Par type d’épargne', 'Por tipo de ahorro'),
    'Bảng chi tiết theo sổ & Xuất CSV': ('Detailed breakdown & CSV export', '存单明细与导出 CSV', '口座明細・CSV出力', '상세 내역 및 CSV 내보내기', 'Détails et export CSV', 'Detalle y exportar CSV'),
    'Chưa có kết quả mô phỏng để tạo báo cáo.': ('No simulation data available for reporting yet.', '暂无模拟数据可生成报告。', 'レポート用データがまだありません。', '보고서를 생성할 데이터가 없습니다.', 'Aucune donnée à exporter.', 'Sin datos para el informe.'),
    'Tải báo cáo tổng hợp (CSV)': ('Download summary report (CSV)', '下载汇总报告 (CSV)', '集計レポートをダウンロード (CSV)', '요약 보고서 다운로드 (CSV)', 'Télécharger le rapport (CSV)', 'Descargar informe (CSV)'),
    'Số dư còn trong sổ': ('Balance in book', '存单内余额', '口座内残高', '통장 내 잔액', 'Solde en compte', 'Saldo en cuenta'),
    'Ngày kết thúc': ('End date', '结束日期', '終了日', '종료일', 'Date de fin', 'Fecha de fin'),
    'Tải lịch sử giao dịch (CSV)': ('Download transactions (CSV)', '下载交易记录 (CSV)', '取引履歴をダウンロード (CSV)', '거래 내역 다운로드 (CSV)', 'Télécharger transactions (CSV)', 'Descargar transacciones (CSV)'),
    'Chưa có giao dịch nào.': ('No transactions yet.', '暂无交易记录。', '取引はまだありません。', '거래 내역이 없습니다.', 'Aucune transaction.', 'Sin transacciones.'),
    'Lịch sử thay đổi lãi suất': ('Rate change history', '利率变更历史', '金利変更履歴', '금리 변경 내역', 'Historique des taux', 'Historial de tasas'),
    'Tải lịch sử lãi suất (CSV)': ('Download rate history (CSV)', '下载利率记录 (CSV)', '金利履歴をダウンロード (CSV)', '금리 내역 다운로드 (CSV)', 'Télécharger les taux (CSV)', 'Descargar tasas (CSV)'),
    'Chưa có thay đổi lãi suất.': ('No rate changes yet.', '暂无利率变更记录。', '金利変更はまだありません。', '금리 변경 내역이 없습니다.', 'Aucun changement de taux.', 'Sin cambios de tasa.'),
    'Công cụ quy đổi ngoại tệ mô phỏng': ('Simulated currency converter: uses reference rates or your edits, not live market data.', '模拟换算工具：使用参考汇率或自定义汇率，非实时市场数据。', '模擬通貨換算：参考レートまたは手動編集値を使用します。', '모의 환율 계산기: 참고 환율 또는 직접 수정한 값을 사용합니다.', 'Convertisseur simulé : taux indicatifs, hors marché réel.', 'Conversor simulado: tasas de referencia, no en vivo.'),
    'Từ': ('From', '从', '変換元', '변환 전', 'De', 'De'),
    'Sang': ('To', '到', '変換先', '변환 후', 'Vers', 'A'),
    'bằng': ('equals', '等于', '＝', '=', 'égale', 'equivale a'),
    'Tỷ giá quy đổi': ('Conversion rate', '换算汇率', '換算レート', '적용 환율', 'Taux de conversion', 'Tasa de conversión'),
    'Bảng tỷ giá đang dùng': ('Reference rates in use', '当前使用汇率表', '適用中のレート一覧', '적용 중인 환율표', 'Taux utilisés', 'Tasas en uso'),
    'Mã': ('Code', '代码', 'コード', '코드', 'Code', 'Código'),
    'Tên': ('Name', '名称', '名称', '이름', 'Nom', 'Nombre'),
    'VND cho 1 đơn vị': ('VND per 1 unit', '每单位折合 VND', '1単位あたり VND', '1단위당 VND', 'VND par unité', 'VND por unidad'),
    'Chưa có dữ liệu.': ('No data yet.', '暂无数据。', 'データがありません。', '데이터가 없습니다.', 'Aucune donnée.', 'Sin datos.'),
    'Ví dụ: 10000, 10.000 hoặc 1.234,50': ('Example: 10000, 10.000 or 1.234,50', '示例：10000、10.000 或 1.234,50', '例：10000、10.000 または 1.234,50', '예: 10000, 10.000 또는 1.234,50', 'Ex. : 10000, 10.000 ou 1.234,50', 'Ej.: 10000, 10.000 o 1.234,50'),
    'Vui lòng nhập số tiền hợp lệ lớn hơn 0 (chỉ dùng chữ số và dấu . hoặc ,).': ('Enter a valid positive number (digits and . or , only).', '请输入大于 0 的有效数字。', '0より大きい有効な数値を入力してください。', '0보다 큰 유효한 숫자를 입력하세요.', 'Saisissez un montant valide supérieur à 0.', 'Ingresa un monto válido mayor a 0.'),
    'Tỷ giá': ('Exchange rate', '汇率', '為替レート', '환율', 'Taux de change', 'Tipo de cambio'),
    'Cảnh báo ngoại tệ': ('Sample rates simulate VND deposits; in Vietnam, real USD deposits earn 0%/year.', '参考利率按越南盾模拟；在越南，实际美元存款年利率为 0%。', '参考金利はVND預金のシミュレーションです（ベトナムのUSD預金金利は0%）。', '샘플 금리는 VND 기준이며 베트남 실제 USD 예금 금리는 연 0%입니다.', 'Taux simulés en VND ; au Vietnam, les dépôts USD rapportent 0 %/an.', 'Tasas simuladas en VND; en Vietnam los depósitos USD rinden 0%/año.'),
    'Chân trang': ('SAVORA 5.1 | Personal savings simulator for learning and presentations. Not a real bank.', 'SAVORA 5.1 | 仅供学习与演示使用的个人储蓄模拟应用，不涉及真实资金。', 'SAVORA 5.1 | 学習・プレゼン用の個人貯蓄シミュレーターです。実資金は扱いません。', 'SAVORA 5.1 | 학습 및 발표용 개인 저축 시뮬레이터입니다. 실제 은행이 아닙니다.', 'SAVORA 5.1 | Simulateur d’épargne éducatif. Aucune transaction réelle.', 'SAVORA 5.1 | Simulador educativo de ahorro personal. No es un banco real.'),

    # Tên sổ mẫu & tiền tệ
    'Sổ tích lũy 12 tháng': ('12-Month Accumulation Book', '12个月积累存单', '12か月積立定期', '12개월 적립 예금', 'Livret 12 mois', 'Depósito 12 meses'),
    'Sổ dự phòng 6 tháng': ('6-Month Emergency Book', '6个月应急存单', '6か月予備定期', '6개월 비상금 예금', 'Livret urgence 6 mois', 'Fondo reserva 6 meses'),
    'Sổ nhận lãi hàng tháng': ('Monthly Income Book', '按月付息存单', '毎月利払定期', '매월 이자 수령 예금', 'Livret revenus mensuels', 'Depósito renta mensual'),
    'Tích lũy du lịch 12 tháng': ('12-Month Travel DCA', '12个月旅游定投', '12か月旅行積立', '12개월 여행 적금', 'Épargne voyage 12 mois', 'Ahorro viaje 12 meses'),
    'Tích lũy học phí 24 tháng': ('24-Month Tuition DCA', '24个月学费定投', '24か月学費積立', '24개월 학비 적금', 'Épargne études 24 mois', 'Ahorro estudios 24 meses'),
    'Quỹ dự phòng khẩn cấp': ('Emergency Fund', '应急备用基金', '緊急予備資金', '비상금 펀드', 'Fonds d’urgence', 'Fondo de emergencia'),
    'Mua thiết bị học tập': ('Study Equipment Fund', '学习设备基金', '学習機器購入資金', '학습 장비 마련', 'Équipement d’étude', 'Equipo de estudio'),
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
    "Đang dùng chế độ cơ bản": "Chế độ cơ bản: chỉ hiển thị thông tin thiết yếu",
    "Đang dùng chế độ nâng cao": "Chế độ nâng cao: đầy đủ thông số & lịch lãi",
    "Mô tả có kỳ hạn": "Gửi một khoản cố định theo kỳ hạn để hưởng mức lãi suất cao và ổn định.",
    "Mô tả không kỳ hạn": "Ví tiết kiệm linh hoạt: gửi thêm hoặc rút tiền bất cứ lúc nào, sinh lãi mỗi ngày.",
    "Mô tả tích lũy": "Góp đều đặn một khoản nhỏ hàng tháng để xây dựng quỹ tài chính bền vững.",
    "Giải thích cuối kỳ": "Nhận cả tiền gốc và toàn bộ tiền lãi một lần vào ngày đáo hạn.",
    "Giải thích hàng tháng": "Nhận tiền lãi đều đặn mỗi tháng; tiền gốc giữ nguyên đến ngày đáo hạn.",
    "Giải thích tái tục": "Tiền lãi được nhập vào gốc theo chu kỳ để hưởng hiệu ứng lãi kép.",
    "Tooltip kỳ hạn": "Kỳ hạn dài thường có lãi suất năm cao hơn; kỳ hạn ngắn giúp bạn rút tiền linh hoạt sớm hơn.",
    "Tooltip lãi suất": "Lãi suất năm áp dụng cho khoản gửi mô phỏng (tính theo số ngày thực tế / 365).",
    "Tooltip quy ước 365": "Công thức chuẩn ngân hàng: Tiền lãi = Số dư × Lãi suất năm × Số ngày thực tế / 365.",
    "Giải thích tích lũy": "Mỗi tháng khoản góp được cộng vào số dư và tính lãi theo ngày thực tế / 365. Góp đầu tháng sinh lãi nhỉnh hơn vì khoản góp được tính lãi ngay trong tháng đó.",
    "Giả định mục tiêu": "Giả định dự báo: khoản góp mỗi tháng và lợi suất kỳ vọng không đổi, nhập lãi hàng tháng (lãi suất năm / 12).",
    "Công cụ quy đổi ngoại tệ mô phỏng": "Công cụ quy đổi ngoại tệ mô phỏng: dùng tỷ giá tham khảo cài sẵn hoặc do bạn tự chỉnh, không phải tỷ giá thị trường trực tuyến.",
    "Cảnh báo ngoại tệ": "Lãi suất mẫu trong ứng dụng là mô phỏng theo VND; thực tế tiền gửi USD tại Việt Nam có lãi suất 0%/năm.",
    "Chân trang": "SAVORA 5.1 | Ứng dụng mô phỏng quản lý tiết kiệm cá nhân phục vụ học tập và thuyết trình. SAVORA không phải ngân hàng và không thực hiện giao dịch tiền thật.",
    "Giải thích rút trước hạn": "Khi rút trước hạn, ngân hàng sẽ tính lại toàn bộ tiền lãi theo lãi suất rút trước hạn trên số ngày thực gửi thay vì lãi suất kỳ hạn ban đầu.",
    "Lưu ý nhận lãi hàng tháng khi rút sớm": "Lưu ý: Với sổ nhận lãi hàng tháng, phần lãi đã nhận vượt quá lãi rút trước hạn thường sẽ được khấu trừ vào tiền gốc khi tất toán.",
    "Cảnh báo lãi suất thực âm": "Lãi suất danh nghĩa thấp hơn lạm phát: số dư tăng trên sổ nhưng sức mua thực tế bị giảm dần theo thời gian.",
    "Giải thích lãi suất thực dương": "Lãi suất danh nghĩa cao hơn lạm phát, giúp bảo toàn và gia tăng sức mua thực tế theo thời gian.",
    "Giải thích bậc thang kỳ hạn": "Chia vốn vào nhiều kỳ hạn gối đầu nhau để vừa hưởng lãi suất cao của kỳ hạn dài, vừa có dòng tiền đáo hạn định kỳ đảm bảo thanh khoản.",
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
# 4. HÀM ĐỊNH DẠNG, CHIP CHỌN NHANH, XÁC NHẬN XÓA & THẺ UI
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
        placeholder=T("Ví dụ: 10000, 10.000 hoặc 1.234,50"),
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


def nut_xoa_co_xac_nhan(ma_hanh_dong, nhan_nut, thong_diep="Bạn có chắc muốn xóa mục này? Thao tác không thể hoàn tác."):
    """Hiển thị nút xóa kèm bước xác nhận an toàn 2 bước trước khi xóa dữ liệu."""
    dang_cho = (st.session_state._cho_xac_nhan_xoa == ma_hanh_dong)
    if not dang_cho:
        if st.button(T(nhan_nut), key=f"req_del_{ma_hanh_dong}", use_container_width=True):
            st.session_state._cho_xac_nhan_xoa = ma_hanh_dong
            st.rerun()
        return False

    st.warning(T(thong_diep))
    c1, c2 = st.columns(2)
    with c1:
        if st.button(T("Xác nhận xóa"), type="primary", key=f"ok_del_{ma_hanh_dong}", use_container_width=True):
            st.session_state._cho_xac_nhan_xoa = None
            return True
    with c2:
        if st.button(T("Hủy"), key=f"cancel_del_{ma_hanh_dong}", use_container_width=True):
            st.session_state._cho_xac_nhan_xoa = None
            st.rerun()
    return False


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
        f'<div class="stat-icon">{icon(bieu_tuong, 22)}</div>'
        '<div>'
        f'<div class="stat-label">{T(nhan)}</div>'
        f'<div class="stat-value">{gia_tri}</div>'
        f'{phu_html}'
        '</div>'
        '</div>'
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
        f'<div><div class="book-k">{T("Tiền lãi dự kiến")}</div><div class="book-v book-v-green">+{dinh_dang_tien(s["tong_lai"])}</div></div>'
        f'<div><div class="book-k">{T("Tổng số tiền nhận được")}</div><div class="book-v">{dinh_dang_tien(s["tong_nhan"])}</div></div>'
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
        f'<div><div class="book-k">{T("Tiền lãi dự kiến")}</div><div class="book-v book-v-green">+{dinh_dang_tien(s["tong_lai"])}</div></div>'
        f'<div><div class="book-k">{T("Số dư cuối kỳ")}</div><div class="book-v">{dinh_dang_tien(s["so_du_cuoi_ky"])}</div></div>'
        '</div>'
        f'<div class="book-prog-bar"><div class="book-prog-fill" style="width:{pct}%"></div></div>'
        '<div class="book-foot">'
        f'<span>{s["ngay_bat_dau"].strftime("%d/%m/%Y")} → {s["ngay_dao_han"].strftime("%d/%m/%Y")}</span>'
        f'<span>{T("Còn lại")}: <b>{nhan_con_lai}</b></span>'
        '</div>'
        '</div>'
    )


def chuan_hoa_ky_han_wizard(gia_tri):
    """Đọc số tháng kể cả khi Streamlit giữ lại nhãn đã định dạng/dịch."""
    try:
        ky_han = int(gia_tri)
    except (TypeError, ValueError):
        chuoi = str(gia_tri)
        chu_so_dau = ""
        for ky_tu in chuoi:
            if ky_tu.isdecimal():
                chu_so_dau += ky_tu
            elif chu_so_dau:
                break
        try:
            ky_han = int(chu_so_dau)
        except (TypeError, ValueError):
            ky_han = 12
    return ky_han if ky_han in LAI_SUAT_MAU else 12


def chuan_hoa_lua_chon_wizard(gia_tri, cac_lua_chon):
    """Quy đổi nhãn đã dịch của widget về mã tiếng Việt dùng trong nghiệp vụ."""
    nhan = str(gia_tri)
    for lua_chon in cac_lua_chon:
        if nhan == lua_chon or nhan in DICH.get(lua_chon, ()):
            return lua_chon
    return cac_lua_chon[0] if cac_lua_chon else ""


def cap_nhat_du_lieu_wizard_san_pham_tu_widget():
    """Lưu bản nháp ví/tích lũy trước khi widget đổi ngôn ngữ, tiền tệ hoặc trang."""
    loai = st.session_state.get("loai_gui_dang_chon")
    if loai == "khong_ky_han" and st.session_state.get("ket_qua_khong_ky_han") is None:
        du_lieu = dict(st.session_state.get("wallet_wizard_data", {}))
        khoa_tien = f"wallet_wizard_goc_{MA_TIEN}"
        if khoa_tien in st.session_state:
            gia_tri = phan_tich_so(st.session_state[khoa_tien])
            if gia_tri is not None and gia_tri > 0:
                du_lieu["tien_goc"] = round(gia_tri, NGOAI_TE[MA_TIEN]["le"]) * TY_GIA
        for khoa_widget, khoa_du_lieu in (
            ("wallet_wizard_ngay", "ngay_bat_dau"),
            ("wallet_wizard_ky", "so_thang"),
            ("wallet_wizard_ls", "lai_suat"),
        ):
            if khoa_widget in st.session_state:
                du_lieu[khoa_du_lieu] = st.session_state[khoa_widget]
        st.session_state["wallet_wizard_data"] = du_lieu

    elif loai == "tich_luy":
        du_lieu = dict(st.session_state.get("tl_wizard_data", {}))
        for khoa_widget, khoa_du_lieu in (
            ("tl_wizard_von_dau", "von_ban_dau"),
            ("tl_wizard_gop_thang", "gop_hang_thang"),
        ):
            khoa_tien = f"{khoa_widget}_{MA_TIEN}"
            if khoa_tien in st.session_state:
                gia_tri = phan_tich_so(st.session_state[khoa_tien])
                if gia_tri is not None and gia_tri >= 0:
                    du_lieu[khoa_du_lieu] = round(gia_tri, NGOAI_TE[MA_TIEN]["le"]) * TY_GIA
        for khoa_widget, khoa_du_lieu in (
            ("tl_wizard_name", "ten_so"),
            ("tl_wizard_months", "so_thang"),
            ("tl_wizard_rate", "lai_suat"),
            ("tl_wizard_timing", "thoi_diem_gop"),
            ("tl_wizard_date", "ngay_bat_dau"),
        ):
            if khoa_widget in st.session_state:
                du_lieu[khoa_du_lieu] = st.session_state[khoa_widget]
        st.session_state["tl_wizard_data"] = du_lieu


def cap_nhat_du_lieu_wizard_ckh_tu_widget():
    """Chép giá trị form kỳ hạn vào bản nháp trước khi widget bị ẩn khi điều hướng."""
    if st.session_state.get("trang") != "Gửi tiết kiệm":
        return
    if st.session_state.get("loai_gui_dang_chon") != "co_ky_han":
        cap_nhat_du_lieu_wizard_san_pham_tu_widget()
        return

    du_lieu = dict(st.session_state.get("ckh_wizard_data", {}))
    khoa_tien = f"ckh_goc_{MA_TIEN}"
    if khoa_tien in st.session_state:
        gia_tri_nhap = phan_tich_so(st.session_state[khoa_tien])
        if gia_tri_nhap is not None and gia_tri_nhap > 0:
            du_lieu["tien_goc"] = round(gia_tri_nhap, NGOAI_TE[MA_TIEN]["le"]) * TY_GIA

    khoa_ten = f"ckh_ten_so_{st.session_state.get('ckh_wizard_language', st.session_state.get('ngon_ngu', 'vi'))}"
    if khoa_ten in st.session_state:
        du_lieu["ten_so"] = str(st.session_state[khoa_ten])
    ngon_ngu_widget = st.session_state.get(
        "ckh_wizard_language", st.session_state.get("ngon_ngu", "vi")
    )
    khoa_ky_han = f"ckh_ky_han_{ngon_ngu_widget}"
    if khoa_ky_han in st.session_state:
        # Streamlit can retain a localized format_func label when language changes.
        du_lieu["ky_han"] = chuan_hoa_ky_han_wizard(st.session_state[khoa_ky_han])
    elif "ckh_ky_han" in st.session_state:
        # Read legacy state safely if an existing session survives a hot upgrade.
        du_lieu["ky_han"] = chuan_hoa_ky_han_wizard(st.session_state["ckh_ky_han"])
    cac_cach_tra = ["Nhận lãi cuối kỳ", "Nhận lãi hàng tháng", "Tái tục cả gốc và lãi"]
    khoa_cach_tra = f"ckh_cach_moi_{ngon_ngu_widget}"
    if khoa_cach_tra in st.session_state:
        du_lieu["cach_tra_lai"] = chuan_hoa_lua_chon_wizard(
            st.session_state[khoa_cach_tra], cac_cach_tra
        )
    elif "ckh_cach_moi" in st.session_state:
        du_lieu["cach_tra_lai"] = chuan_hoa_lua_chon_wizard(
            st.session_state["ckh_cach_moi"], cac_cach_tra
        )
    if "ckh_ngay" in st.session_state:
        du_lieu["ngay_gui"] = st.session_state["ckh_ngay"]
    khoa_lai = f"ckh_ls_moi_{du_lieu.get('ky_han', 12)}"
    if khoa_lai in st.session_state:
        du_lieu["lai_suat"] = float(st.session_state[khoa_lai])
    cac_tan_suat = ["Hàng tháng", "Hàng quý", "6 tháng một lần", "Hàng năm"]
    khoa_tan_suat = f"ckh_ts_moi_{ngon_ngu_widget}"
    if khoa_tan_suat in st.session_state:
        du_lieu["tan_suat"] = chuan_hoa_lua_chon_wizard(
            st.session_state[khoa_tan_suat], cac_tan_suat
        )
    elif "ckh_ts_moi" in st.session_state:
        du_lieu["tan_suat"] = chuan_hoa_lua_chon_wizard(
            st.session_state["ckh_ts_moi"], cac_tan_suat
        )
    st.session_state["ckh_wizard_data"] = du_lieu


def chon_trang(ten_trang, loai_gui=None):
    cap_nhat_du_lieu_wizard_ckh_tu_widget()
    st.session_state.trang = ten_trang
    st.session_state._cho_xac_nhan_xoa = None
    if ten_trang == "Gửi tiết kiệm":
        st.session_state.loai_gui_dang_chon = loai_gui
        if loai_gui is None:
            st.session_state.ckh_wizard_step = 1
        elif loai_gui == "co_ky_han" and st.session_state.ckh_wizard_step < 2:
            st.session_state.ckh_wizard_step = 2
        elif loai_gui == "khong_ky_han" and st.session_state.wallet_wizard_step < 2:
            st.session_state.wallet_wizard_step = 2
        elif loai_gui == "tich_luy" and st.session_state.tl_wizard_step < 2:
            st.session_state.tl_wizard_step = 2


def dong_goi_vi_kkh(ma_vi, ten_vi, ket_qua=None):
    return {
        "id": ma_vi,
        "ten_so": ten_vi,
        "ket_qua": ket_qua,
        "tham_so": dict(st.session_state.kkh_tham_so),
        "giao_dich": list(st.session_state.giao_dich),
        "thay_doi_lai_suat": list(st.session_state.thay_doi_lai_suat),
        "can_tinh_lai": bool(st.session_state.kkh_can_tinh_lai),
    }


def lay_danh_sach_vi_kkh():
    """Nâng dữ liệu ví đơn cũ lên danh sách ví, giữ nguyên các phiên đang chạy."""
    ds_vi = st.session_state.setdefault("danh_sach_vi_kkh", [])
    ma_hien_tai = st.session_state.get("kkh_hien_tai_id")
    if st.session_state.get("ket_qua_khong_ky_han") is not None:
        da_co = any(v.get("id") == ma_hien_tai for v in ds_vi) if ma_hien_tai is not None else False
        if not da_co:
            ma_moi = ma_hien_tai if ma_hien_tai is not None else tao_id_moi()
            ten_vi = f"Ví không kỳ hạn {len(ds_vi) + 1}"
            ds_vi.append(dong_goi_vi_kkh(ma_moi, ten_vi, st.session_state.ket_qua_khong_ky_han))
            st.session_state.kkh_hien_tai_id = ma_moi
    return ds_vi


def dong_bo_vi_kkh_hien_tai():
    """Lưu thay đổi của ví đang mở vào đúng bản ghi trong danh sách."""
    ma_hien_tai = st.session_state.get("kkh_hien_tai_id")
    if ma_hien_tai is None or st.session_state.get("ket_qua_khong_ky_han") is None:
        return
    ds_vi = lay_danh_sach_vi_kkh()
    for i, vi in enumerate(ds_vi):
        if vi.get("id") == ma_hien_tai:
            ds_vi[i] = dong_goi_vi_kkh(ma_hien_tai, vi.get("ten_so", "Ví không kỳ hạn"),
                                      st.session_state.ket_qua_khong_ky_han)
            return


def bat_dau_tao_vi_kkh():
    """Bắt đầu một ví mới, không ghi đè các ví đã lưu."""
    dong_bo_vi_kkh_hien_tai()
    ds_vi = lay_danh_sach_vi_kkh()
    st.session_state.trang = "Gửi tiết kiệm"
    st.session_state.loai_gui_dang_chon = "khong_ky_han"
    st.session_state.kkh_hien_tai_id = None
    st.session_state.ket_qua_khong_ky_han = None
    st.session_state.kkh_tham_so = dict(MAC_DINH_STATE["kkh_tham_so"])
    st.session_state.giao_dich = []
    st.session_state.thay_doi_lai_suat = []
    st.session_state.kkh_can_tinh_lai = False
    st.session_state.kkh_hanh_dong = None
    st.session_state.wallet_wizard_step = 2
    for khoa in list(st.session_state.keys()):
        if str(khoa).startswith("wallet_wizard_") and khoa not in ("wallet_wizard_step", "wallet_wizard_data"):
            del st.session_state[khoa]
    st.session_state.wallet_wizard_data = {
        "tien_goc": 50_000_000.0,
        "ten_so": f"Ví không kỳ hạn {len(ds_vi) + 1}",
        "ngay_bat_dau": date.today(),
        "lai_suat": 0.5,
        "so_thang": 12,
    }
    xoa_o_nhap_kkh()


def mo_vi_kkh(ma_vi):
    """Mở một ví cụ thể từ màn hình Theo dõi."""
    dong_bo_vi_kkh_hien_tai()
    vi = next((v for v in lay_danh_sach_vi_kkh() if v.get("id") == ma_vi), None)
    if vi is None:
        return
    st.session_state.kkh_hien_tai_id = vi["id"]
    st.session_state.kkh_tham_so = dict(vi["tham_so"])
    st.session_state.giao_dich = list(vi["giao_dich"])
    st.session_state.thay_doi_lai_suat = list(vi["thay_doi_lai_suat"])
    st.session_state.ket_qua_khong_ky_han = vi["ket_qua"]
    st.session_state.kkh_can_tinh_lai = bool(vi.get("can_tinh_lai", False))
    st.session_state.kkh_hanh_dong = None
    st.session_state.trang = "Gửi tiết kiệm"
    st.session_state.loai_gui_dang_chon = "khong_ky_han"


def tong_hop_ket_qua_kkh(ds_vi=None):
    """Tổng hợp số dư và lịch sử của các ví không kỳ hạn đang hoạt động."""
    ds_vi = lay_danh_sach_vi_kkh() if ds_vi is None else ds_vi
    cac_kq = [
        (vi, vi.get("ket_qua")) for vi in ds_vi
        if vi.get("ket_qua") is not None and not vi.get("can_tinh_lai", False)
    ]
    if not cac_kq:
        return None

    cac_moc = [kq.get("chuoi_thoi_gian", []) for _, kq in cac_kq]
    cac_ngay = sorted({ngay for chuoi in cac_moc for ngay, _ in chuoi})
    chuoi_tong = []
    for ngay in cac_ngay:
        tong = 0.0
        for chuoi in cac_moc:
            gia_tri = 0.0
            for moc, so_du in chuoi:
                if moc > ngay:
                    break
                gia_tri = so_du
            tong += gia_tri
        chuoi_tong.append((ngay, tong))

    giao_dich = []
    for vi, kq in cac_kq:
        for gd in kq.get("lich_gd_chi_tiet", []):
            giao_dich.append({**gd, "ten_vi": vi.get("ten_so", "Ví không kỳ hạn")})
    giao_dich.sort(key=lambda gd: gd["ngay"])
    return {
        "von_goc_rong": sum(kq.get("von_goc_rong", 0.0) for _, kq in cac_kq),
        "tong_lai": sum(kq.get("tong_lai", 0.0) for _, kq in cac_kq),
        "so_du": sum(kq.get("so_du", 0.0) for _, kq in cac_kq),
        "tien_goc": sum(kq.get("tien_goc", 0.0) for _, kq in cac_kq),
        "tong_gui_them": sum(kq.get("tong_gui_them", 0.0) for _, kq in cac_kq),
        "tong_rut": sum(kq.get("tong_rut", 0.0) for _, kq in cac_kq),
        "chuoi_thoi_gian": chuoi_tong,
        "lich_gd_chi_tiet": giao_dich,
        "ngay_bat_dau": min(kq["ngay_bat_dau"] for _, kq in cac_kq),
        "ngay_ket_thuc": max(kq["ngay_ket_thuc"] for _, kq in cac_kq),
        "so_luong": len(cac_kq),
    }


def ve_tien_trinh_gui(buoc_hien_tai):
    """Hiển thị tiến trình chọn sản phẩm, nhập liệu, xem trước và xác nhận."""
    cac_buoc = ["Chọn sản phẩm", "Số tiền", "Thiết lập", "Xem trước", "Xác nhận"]
    html_buoc = []
    for so_buoc, nhan in enumerate(cac_buoc, 1):
        lop = "is-current" if so_buoc == buoc_hien_tai else ("is-done" if so_buoc < buoc_hien_tai else "is-upcoming")
        html_buoc.append(
            f'<span class="step-pill {lop}"><span class="step-num">{so_buoc}</span>{html.escape(T(nhan))}</span>'
        )
    st.markdown(f'<div class="step-bar">{"".join(html_buoc)}</div>', unsafe_allow_html=True)
    st.progress(buoc_hien_tai / len(cac_buoc))


# ============================================================
# 5. MODULE TÍNH TOÁN TÀI CHÍNH CHUẨN HÓA (GIỮ NGUYÊN CÔNG THỨC)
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
    Mô phỏng lãi kép danh nghĩa và sức mua sau lạm phát.
    lai_suat_danh_nghia là lãi suất danh nghĩa năm (APR), nhập lãi m lần/năm.
    Lãi suất thực hiệu dụng năm được tính từ lợi suất danh nghĩa hiệu dụng.
    """
    r = float(lai_suat_danh_nghia) / 100.0
    inf = float(ty_le_lam_phat) / 100.0
    m = int(tan_suat)
    years = float(so_nam)
    principal = float(tien_goc)

    if m <= 0:
        raise ValueError("Tần suất nhập lãi phải lớn hơn 0.")
    if principal < 0:
        raise ValueError("Tiền gốc không được âm.")
    if r <= -1.0 or inf <= -1.0:
        raise ValueError("Lãi suất và lạm phát phải lớn hơn -100%.")
    if years < 0:
        raise ValueError("Thời gian không được âm.")

    # Lợi suất danh nghĩa hiệu dụng năm tương ứng với APR và tần suất nhập lãi.
    lai_suat_hieu_dung = (1.0 + r / m) ** m - 1.0
    lai_suat_thuc = ((1.0 + lai_suat_hieu_dung) / (1.0 + inf) - 1.0) * 100.0

    gia_tri_danh_nghia = principal * ((1.0 + r / m) ** (m * years))
    suc_mua_thuc = gia_tri_danh_nghia / ((1.0 + inf) ** years)
    lai_danh_nghia = gia_tri_danh_nghia - principal
    lai_thuc = suc_mua_thuc - principal
    hao_hut = gia_tri_danh_nghia - suc_mua_thuc

    so_buoc = max(4, int(round(years * 2)))
    moc_nam = [round(years * i / so_buoc, 2) for i in range(so_buoc + 1)]
    ds_danh_nghia = [principal * ((1.0 + r / m) ** (m * t)) for t in moc_nam]
    ds_thuc = [v / ((1.0 + inf) ** t) for v, t in zip(ds_danh_nghia, moc_nam)]

    return {
        "lai_suat_thuc": lai_suat_thuc,
        "lai_suat_danh_nghia_hieu_dung": lai_suat_hieu_dung * 100.0,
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
    """
    Mô phỏng tất toán trước hạn theo quy ước:
    - Lãi cuối kỳ: tính lãi rút trước hạn trên gốc ban đầu.
    - Lãi hàng tháng: tính lãi rút trên gốc, sau đó khấu trừ lãi đã trả
      khỏi khoản tiền chi trả để tránh nhận trùng.
    - Tái tục gốc và lãi: các chu kỳ tái tục đã hoàn tất được nhập gốc;
      phần chu kỳ đang chạy hưởng lãi suất rút trước hạn.
    Đây là mô hình giả định cho bài tập, không thay thế điều khoản ngân hàng.
    """
    ngay_bat_dau = so_tiet_kiem["ngay_bat_dau"]
    ngay_dao_han = so_tiet_kiem["ngay_dao_han"]
    if ngay_rut < ngay_bat_dau or ngay_rut >= ngay_dao_han:
        raise ValueError("Ngày rút phải nằm sau ngày gửi và trước ngày đáo hạn.")

    so_ngay = (ngay_rut - ngay_bat_dau).days
    tien_goc = float(so_tiet_kiem["tien_goc"])
    lai_nam = float(so_tiet_kiem["lai_suat"]) / 100.0
    lai_rut_nam = float(lai_suat_rut) / 100.0
    cach_tra = so_tiet_kiem["cach_tra_lai"]

    lai_da_tra = 0.0
    if cach_tra == "Nhận lãi hàng tháng":
        lai_da_tra = sum(
            float(ky.get("Lãi đã trả", 0.0))
            for moc, ky in zip(
                so_tiet_kiem["chuoi_thoi_gian"][1:],
                so_tiet_kiem["bang_lich"]
            )
            if moc[0] <= ngay_rut
        )
        lai_rut_duoc_huong = tien_goc * lai_rut_nam * so_ngay / 365.0
        lai_hop_dong = tien_goc * lai_nam * so_ngay / 365.0
        tong_nhan_lai = tien_goc + lai_rut_duoc_huong - lai_da_tra

    elif cach_tra == "Tái tục cả gốc và lãi":
        tan_suat = so_tiet_kiem.get("tan_suat", "Hàng tháng")
        khoang_thang = {
            "Hàng tháng": 1,
            "Hàng quý": 3,
            "6 tháng một lần": 6,
            "Hàng năm": 12,
        }.get(tan_suat, 1)

        so_du_tai_tuc = tien_goc
        moc_ky = ngay_bat_dau
        ky = 1
        while True:
            moc_tiep = min(them_thang(ngay_bat_dau, ky * khoang_thang), ngay_dao_han)
            if moc_tiep > ngay_rut:
                break
            ngay_ky = (moc_tiep - moc_ky).days
            so_du_tai_tuc += so_du_tai_tuc * lai_nam * ngay_ky / 365.0
            moc_ky = moc_tiep
            ky += 1
            if moc_ky >= ngay_rut or moc_ky >= ngay_dao_han:
                break

        so_ngay_ky_hien_tai = max((ngay_rut - moc_ky).days, 0)
        lai_phat_sinh_ky_hien_tai = so_du_tai_tuc * lai_rut_nam * so_ngay_ky_hien_tai / 365.0
        lai_hop_dong_ky_hien_tai = so_du_tai_tuc * lai_nam * so_ngay_ky_hien_tai / 365.0
        lai_rut_duoc_huong = (so_du_tai_tuc - tien_goc) + lai_phat_sinh_ky_hien_tai
        lai_hop_dong = (so_du_tai_tuc - tien_goc) + lai_hop_dong_ky_hien_tai
        lai_da_tra = 0.0
        tong_nhan_lai = so_du_tai_tuc + lai_phat_sinh_ky_hien_tai

    else:  # Nhận lãi cuối kỳ
        lai_rut_duoc_huong = tien_goc * lai_rut_nam * so_ngay / 365.0
        lai_hop_dong = tien_goc * lai_nam * so_ngay / 365.0
        tong_nhan_lai = tien_goc + lai_rut_duoc_huong

    lai_bi_giam = max(lai_hop_dong - lai_rut_duoc_huong, 0.0)
    return {
        "so_ngay": so_ngay,
        "lai_suat_ban_dau": float(so_tiet_kiem["lai_suat"]),
        "lai_suat_rut": float(lai_suat_rut),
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


def tinh_gop_hang_thang_can_thiet(muc_tieu, hien_tai, so_thang, lai_suat,
                                  thoi_diem_gop="Góp cuối tháng"):
    """Tính số tiền cần góp mỗi tháng để đạt mục tiêu sau đúng so_thang tháng."""
    n = max(int(so_thang), 1)
    r = float(lai_suat) / 100.0 / 12.0
    if r == 0:
        return max(float(muc_tieu) - float(hien_tai), 0.0) / n
    he_so = (1.0 + r) ** n
    thieu = max(float(muc_tieu) - float(hien_tai) * he_so, 0.0)
    if thieu == 0:
        return 0.0
    pmt = thieu * r / (he_so - 1.0)
    if thoi_diem_gop == "Góp đầu tháng":
        pmt /= (1.0 + r)
    return pmt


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

    # Phân tách rõ: lãi đã tích lũy/đã nhận vs lãi dự kiến đến đáo hạn
    lai_da_tich_luy = lai_da_nhan_ngoai + lai_kkh
    lai_du_kien = max(tong_lai - lai_da_tich_luy, 0.0)

    tong_mt = sum(m["muc_tieu"] for m in danh_sach_muc_tieu)
    tong_co = sum(min(m["hien_tai"], m["muc_tieu"]) for m in danh_sach_muc_tieu)
    tien_do_mt = (tong_co / tong_mt * 100.0) if tong_mt > 0 else 0.0

    tat_ca_so_ky_han = list(danh_sach_so) + list(danh_sach_tich_luy)
    so_sap_dao_han = [
        s for s in tat_ca_so_ky_han
        if xac_dinh_trang_thai_so(s["ngay_dao_han"])[0] == "Sắp đáo hạn"
    ]
    so_dang_hoat_dong = sum(
        1 for s in tat_ca_so_ky_han
        if xac_dinh_trang_thai_so(s["ngay_dao_han"])[0] != "Đã đáo hạn"
    ) + (kkh.get("so_luong", 1) if kkh else 0)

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
        "lai_da_tich_luy": lai_da_tich_luy,
        "lai_du_kien": lai_du_kien,
        "tong_so_du_trong_so": tong_so_du_trong_so,
        "tong_gia_tri_tiet_kiem": tong_gia_tri_tiet_kiem,
        "so_luong_so": len(danh_sach_so) + len(danh_sach_tich_luy) + (kkh.get("so_luong", 1) if kkh else 0),
        "so_dang_hoat_dong": so_dang_hoat_dong,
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
    for k in list(st.session_state.keys()):
        if str(k).startswith("kkh_") and k not in ("kkh_tham_so", "kkh_can_tinh_lai", "kkh_hanh_dong"):
            del st.session_state[k]


def xoa_o_nhap_tien_kkh():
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
    """Nạp bộ dữ liệu mẫu đồng nhất cho toàn bộ ứng dụng SAVORA 5.1."""
    hom_nay = date.today()
    st.session_state.bo_dem_id = 1
    st.session_state.danh_sach_vi_kkh = []
    st.session_state.kkh_hien_tai_id = None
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
    st.session_state._cho_xac_nhan_xoa = None
    st.session_state.thong_bao_demo = "Đã nạp dữ liệu mẫu thành công!"


def dat_lai_du_lieu():
    xoa_o_nhap_kkh()
    for khoa in list(st.session_state.keys()):
        if str(khoa).startswith(("ckh_", "wallet_wizard_", "tl_wizard_")):
            del st.session_state[khoa]
    st.session_state.ckh_wizard_step = 1
    st.session_state.ckh_wizard_language = st.session_state.get("ngon_ngu", "vi")
    st.session_state.ckh_wizard_data = dict(MAC_DINH_STATE["ckh_wizard_data"])
    st.session_state.wallet_wizard_step = 1
    st.session_state.wallet_wizard_data = dict(MAC_DINH_STATE["wallet_wizard_data"])
    st.session_state.tl_wizard_step = 1
    st.session_state.tl_wizard_data = dict(MAC_DINH_STATE["tl_wizard_data"])
    st.session_state.loai_gui_dang_chon = None
    st.session_state.mt_mo_form_tao = False
    st.session_state.kkh_tham_so = dict(MAC_DINH_STATE["kkh_tham_so"])
    st.session_state.danh_sach_so = []
    st.session_state.so_xem_truoc = None
    st.session_state.danh_sach_tich_luy = []
    st.session_state.tl_xem_truoc = None
    st.session_state.danh_sach_vi_kkh = []
    st.session_state.kkh_hien_tai_id = None
    st.session_state.giao_dich = []
    st.session_state.thay_doi_lai_suat = []
    st.session_state.ket_qua_khong_ky_han = None
    st.session_state.kkh_can_tinh_lai = False
    st.session_state.ket_qua_so_sanh = None
    st.session_state.danh_sach_muc_tieu = []
    st.session_state.hien_so_du = False
    st.session_state.kkh_hanh_dong = None
    st.session_state._cho_xac_nhan_xoa = None
    st.session_state.thong_bao_demo = "Đã đặt lại toàn bộ dữ liệu."


# ============================================================
# 7. THANH ĐIỀU HƯỚNG TỐI GIẢN (5 NHÓM CHÍNH + 2 CHẾ ĐỘ + CÀI ĐẶT RÚT GỌN)
# ============================================================

LOGO_SVG = f'<span style="color:#15803D;display:flex">{icon("gem", 26)}</span>'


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
        f'<span class="sidebar-brand-ver">5.1</span></div>'
        f'<div class="sidebar-brand-sub">{T("Nền tảng mô phỏng tiết kiệm cá nhân")}</div>',
        unsafe_allow_html=True
    )

    st.markdown(f'<div class="nav-group-label">{T("Điều hướng")}</div>', unsafe_allow_html=True)
    with st.container(border=True):
        for ten_muc in MA_TRANG:
            ve_nut_menu(ten_muc)

    st.markdown(f'<div class="nav-group-label">{T("Chế độ giao diện")}</div>', unsafe_allow_html=True)
    with st.container(border=True):
        la_nang_cao = st.toggle(
            T("Chế độ nâng cao"),
            key="che_do_nang_cao",
            help=T("Đang dùng chế độ nâng cao")
        )
        st.caption(T("Đang dùng chế độ nâng cao") if la_nang_cao else T("Đang dùng chế độ cơ bản"))

    st.markdown(f'<div class="nav-group-label">{T("Chế độ demo")}</div>', unsafe_allow_html=True)
    st.button(
        T("Nạp dữ liệu mẫu"), key="demo_load_sb", use_container_width=True,
        on_click=nap_du_lieu_mau
    )

    if nut_xoa_co_xac_nhan("reset_all", "Đặt lại dữ liệu", "Bạn có chắc muốn đặt lại toàn bộ dữ liệu mô phỏng?"):
        dat_lai_du_lieu()
        st.rerun()

    st.divider()
    mo_cai_dat = (st.session_state.get("ma_tien", "VND") != "VND")
    with st.expander(T("Cài đặt"), expanded=mo_cai_dat):
        MA_TIEN = st.selectbox(
            T("Loại tiền tệ"),
            list(NGOAI_TE),
            format_func=lambda m: f"{m} - {T(NGOAI_TE[m]['ten'])}",
            key="ma_tien",
            on_change=cap_nhat_du_lieu_wizard_ckh_tu_widget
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
            on_change=cap_nhat_du_lieu_wizard_ckh_tu_widget,
            format_func=lambda ma: NGON_NGU[ma]
        )

    co_nn = NGON_NGU[st.session_state.ngon_ngu].split()[0]
    che_do_nhan = T("Chế độ nâng cao") if la_nang_cao else T("Chế độ cơ bản")
    st.markdown(
        f'<div class="sidebar-meta-pill">'
        f'<span>{MA_TIEN}</span><span>·</span>'
        f'<span>{float(st.session_state.lam_phat_gia_dinh):.1f}%</span><span>·</span>'
        f'<span>{co_nn}</span></div>',
        unsafe_allow_html=True
    )
    st.caption(f"{T('Phiên bản SAVORA 5.1')} · {che_do_nhan}")

if st.session_state.thong_bao_demo:
    st.toast(T(st.session_state.thong_bao_demo))
    st.session_state.thong_bao_demo = None

trang = st.session_state.trang
LA_NANG_CAO = bool(st.session_state.che_do_nang_cao)
LAM_PHAT_MAC_DINH = float(st.session_state.lam_phat_gia_dinh)

if MA_TIEN != "VND":
    st.warning(f"[{MA_TIEN}] {T('Cảnh báo ngoại tệ')}")


# ============================================================
# A. TRANG TỔNG QUAN (GỌN GÀNG, CHỈ HIỂN THỊ THÔNG TIN CỐT LÕI)
# ============================================================

if trang == "Tổng quan":

    ds_so = st.session_state.danh_sach_so
    ds_tl = st.session_state.danh_sach_tich_luy
    ds_kkh = lay_danh_sach_vi_kkh()
    kkh = tong_hop_ket_qua_kkh(ds_kkh)
    ds_mt = st.session_state.danh_sach_muc_tieu
    th = tong_hop_danh_muc(ds_so, kkh, ds_mt, ds_tl)

    c_head, c_toggle = st.columns([4, 1.3])
    with c_head:
        st.markdown(
            f'<div class="page-header"><div>'
            f'<div class="page-title">{T("Tổng quan")}</div>'
            f'<div class="page-sub">{T("Nền tảng mô phỏng tiết kiệm cá nhân")}</div>'
            f'</div></div>',
            unsafe_allow_html=True
        )
    with c_toggle:
        st.write("")
        hien = st.toggle(T("Hiện số dư"), key="hien_so_du")

    def an_hien(so_vnd):
        return dinh_dang_tien(so_vnd) if hien else "••••••••"

    if any(vi.get("can_tinh_lai", False) for vi in ds_kkh):
        st.warning(
            f"**{T('Tiết kiệm không kỳ hạn')}:** "
            f"{T('Thông số đã thay đổi. Vui lòng tính toán lại để cập nhật kết quả.')}"
        )

    # Thẻ Hero: Tổng tài sản tiết kiệm + phân tách rõ 2 loại tiền lãi
    st.markdown(
        f"""
        <div class="hero-balance">
            <div class="hero-balance-content">
                <div class="hero-title">{T("Tổng tài sản tiết kiệm")}</div>
                <div class="hero-amount">{an_hien(th["tong_gia_tri_tiet_kiem"])}</div>
                <div class="hero-sub-row">
                    <div>{icon("coins", 15)} {T("Tổng vốn đã gửi")}: <b>{an_hien(th["tong_goc"])}</b></div>
                    <div>{icon("trending-up", 15)} {T("Lãi dự kiến")}: <b>+{an_hien(th["lai_du_kien"])}</b></div>
                    <div>{icon("percent", 15)} {T("Lãi đã tích lũy / đã nhận")}: <b>+{an_hien(th["lai_da_tich_luy"])}</b></div>
                </div>
            </div>
            <svg class="hero-svg-bg" viewBox="0 0 400 160" preserveAspectRatio="none">
                <rect x="200" y="90" width="22" height="70" rx="4" fill="#FFFFFF" opacity="0.22"/>
                <rect x="245" y="70" width="22" height="90" rx="4" fill="#FFFFFF" opacity="0.28"/>
                <rect x="290" y="50" width="22" height="110" rx="4" fill="#FFFFFF" opacity="0.34"/>
                <rect x="335" y="30" width="22" height="130" rx="4" fill="#FFFFFF" opacity="0.42"/>
                <path d="M0 140 Q 100 130, 170 95 T 310 55 T 400 35"
                      stroke="#86EFAC" stroke-width="3" fill="none"/>
            </svg>
        </div>
        """,
        unsafe_allow_html=True
    )

    # Cảnh báo các khoản sắp đến ngày đáo hạn
    if th["so_sap_dao_han"]:
        col_al, col_al_btn = st.columns([4, 1.4])
        with col_al:
            ten_cac_so = ", ".join(T(s["ten_so"]) for s in th["so_sap_dao_han"])
            st.warning(
                f"**{T('Các khoản sắp đến ngày đáo hạn')}:** "
                f"{T('Có sổ tiết kiệm sắp đáo hạn trong 30 ngày tới')} ({ten_cac_so})."
            )
        with col_al_btn:
            st.button(
                T("Xem lịch đáo hạn"),
                key="btn_xem_dh_ov",
                on_click=chon_trang,
                args=("Theo dõi",),
                use_container_width=True
            )

    # 4 Summary Cards gọn gàng
    cols_kpi = st.columns(4, gap="medium")
    with cols_kpi[0]:
        st.markdown(ve_the_tong_quan("coins", "Tổng vốn đã gửi", an_hien(th["tong_goc"])), unsafe_allow_html=True)
    with cols_kpi[1]:
        st.markdown(
            ve_the_tong_quan(
                "percent", "Tổng tiền lãi", an_hien(th["tong_lai"]),
                f"{T('Lãi dự kiến')}: {an_hien(th['lai_du_kien'])}" if hien else ""
            ),
            unsafe_allow_html=True
        )
    with cols_kpi[2]:
        st.markdown(
            ve_the_tong_quan(
                "folder", "Sổ đang hoạt động", str(th["so_dang_hoat_dong"]),
                f"{len(th['so_sap_dao_han'])} {T('Sắp đáo hạn').lower()}" if th["so_sap_dao_han"] else ""
            ),
            unsafe_allow_html=True
        )
    with cols_kpi[3]:
        st.markdown(
            ve_the_tong_quan(
                "target", "Tiến độ mục tiêu tiết kiệm", f"{th['tien_do_mt']:.1f}%",
                f"{len(ds_mt)} {T('Mục tiêu')}" if ds_mt else ""
            ),
            unsafe_allow_html=True
        )

    # Trạng thái trống thân thiện hoặc Biểu đồ tổng quan + Tiến độ mục tiêu
    if not (ds_so or ds_tl or kkh):
        st.markdown(
            f'<div class="empty-box">'
            f'<div class="empty-icon">{icon("piggy-bank", 26)}</div>'
            f'<div class="empty-title">{T("Bắt đầu hành trình tiết kiệm của bạn")}</div>'
            f'<div class="empty-text">{T("Tạo khoản tiết kiệm đầu tiên chỉ trong vài bước hoặc nạp dữ liệu mẫu để trải nghiệm ngay.")}</div>'
            f'</div>',
            unsafe_allow_html=True
        )
        _, b_left, b_right, _ = st.columns([1.2, 1.6, 1.4, 1.2])
        with b_left:
            st.button(
                T("+ Gửi tiết kiệm ngay"),
                type="primary",
                key="btn_start_ov",
                on_click=chon_trang,
                args=("Gửi tiết kiệm", None),
                use_container_width=True
            )
        with b_right:
            st.button(
                T("Nạp dữ liệu mẫu"), key="demo_load_ov", use_container_width=True,
                on_click=nap_du_lieu_mau
            )
    else:
        col_chart, col_side = st.columns([1.55, 1], gap="medium")
        with col_chart:
            with st.container(border=True):
                st.markdown(
                    f'<div class="chart-title">{T("Biểu đồ tổng quan tài sản theo thời gian")} ({MA_TIEN})</div>',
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
                    height=275
                )

        with col_side:
            with st.container(border=True):
                st.markdown(f'<div class="chart-title">{T("Mục tiêu tiết kiệm")}</div>', unsafe_allow_html=True)
                if ds_mt:
                    for mt in ds_mt[:3]:
                        st.markdown(
                            f"**{html.escape(T(mt['ten']))}** — `{mt['phan_tram']:.1f}%`"
                        )
                        st.progress(min(mt["phan_tram"] / 100.0, 1.0))
                        st.caption(
                            f"{an_hien(mt['hien_tai'])} / {an_hien(mt['muc_tieu'])}"
                        )
                    st.button(
                        T("Xem tất cả"),
                        key="btn_ov_goals",
                        on_click=chon_trang,
                        args=("Kế hoạch tài chính",),
                        use_container_width=True
                    )
                else:
                    st.caption(T("Chưa có mục tiêu tiết kiệm nào."))
                    st.button(
                        T("+ Tạo mục tiêu"),
                        key="btn_ov_new_goal",
                        on_click=chon_trang,
                        args=("Kế hoạch tài chính",),
                        use_container_width=True
                    )

        # 3 hành động nhanh gọn gàng
        st.markdown(f'<div class="section-title">{T("Hành động nhanh")}</div>', unsafe_allow_html=True)
        q1, q2, q3 = st.columns(3, gap="medium")
        with q1:
            st.button(
                T("+ Gửi tiết kiệm ngay"), type="primary",
                key="qa_save", on_click=chon_trang, args=("Gửi tiết kiệm", None),
                use_container_width=True
            )
        with q2:
            st.button(
                T("Kế hoạch tài chính"),
                key="qa_plan", on_click=chon_trang, args=("Kế hoạch tài chính",),
                use_container_width=True
            )
        with q3:
            st.button(
                T("Theo dõi"),
                key="qa_track", on_click=chon_trang, args=("Theo dõi",),
                use_container_width=True
            )


# ============================================================
# B. GỬI TIẾT KIỆM (3 FEATURE CARDS -> GIAO DIỆN CHUYÊN BIỆT)
# ============================================================

elif trang == "Gửi tiết kiệm":

    loai_dang_chon = st.session_state.loai_gui_dang_chon

    if loai_dang_chon is None:
        st.markdown(
            f'<div class="page-header"><div>'
            f'<div class="page-title">{T("Gửi tiết kiệm")}</div>'
            f'<div class="page-sub">{T("Chọn hình thức tiết kiệm phù hợp với bạn")}</div>'
            f'</div></div>',
            unsafe_allow_html=True
        )
        ve_tien_trinh_gui(1)

        c1, c2, c3 = st.columns(3, gap="medium")
        with c1:
            st.markdown(
                f'<div class="feature-card"><div>'
                f'<div class="feature-icon">{icon("layers", 24)}</div>'
                f'<div class="feature-title">{T("Tiết kiệm có kỳ hạn")}</div>'
                f'<div class="feature-desc">{T("Mô tả có kỳ hạn")}</div>'
                f'</div><div><span class="feature-tag">{T("Lãi suất từ 2,0% – 5,9%/năm")}</span></div></div>',
                unsafe_allow_html=True
            )
            st.button(
                T("Chọn có kỳ hạn"), type="primary", key="pick_ckh",
                on_click=chon_trang, args=("Gửi tiết kiệm", "co_ky_han"),
                use_container_width=True
            )

        with c2:
            st.markdown(
                f'<div class="feature-card"><div>'
                f'<div class="feature-icon">{icon("landmark", 24)}</div>'
                f'<div class="feature-title">{T("Tiết kiệm không kỳ hạn")}</div>'
                f'<div class="feature-desc">{T("Mô tả không kỳ hạn")}</div>'
                f'</div><div><span class="feature-tag">{T("Rút linh hoạt 24/7")}</span></div></div>',
                unsafe_allow_html=True
            )
            st.button(
                T("Tạo ví không kỳ hạn"), type="primary", key="pick_kkh",
                on_click=bat_dau_tao_vi_kkh,
                use_container_width=True
            )

        with c3:
            st.markdown(
                f'<div class="feature-card"><div>'
                f'<div class="feature-icon">{icon("piggy-bank", 24)}</div>'
                f'<div class="feature-title">{T("Tiết kiệm tích lũy")}</div>'
                f'<div class="feature-desc">{T("Mô tả tích lũy")}</div>'
                f'</div><div><span class="feature-tag">{T("Góp đều hàng tháng")}</span></div></div>',
                unsafe_allow_html=True
            )
            st.button(
                T("Chọn tích lũy"), type="primary", key="pick_tl",
                on_click=chon_trang, args=("Gửi tiết kiệm", "tich_luy"),
                use_container_width=True
            )

    # --------------------------------------------------------
    # 3.1. TIẾT KIỆM CÓ KỲ HẠN (WIZARD HƯỚNG DẪN 5 BƯỚC)
    # --------------------------------------------------------
    elif loai_dang_chon == "co_ky_han":
        st.markdown(
            f'<div class="page-header"><div>'
            f'<div class="page-title">{T("Tiết kiệm có kỳ hạn")}</div>'
            f'<div class="page-sub">{T("Mô tả có kỳ hạn")}</div>'
            f'</div></div>',
            unsafe_allow_html=True
        )

        buoc = max(2, min(int(st.session_state.ckh_wizard_step), 5))
        ve_tien_trinh_gui(buoc)
        st.caption(T("Thông tin đã lưu nháp, bạn có thể quay lại mà không mất dữ liệu."))
        du_lieu_nhap = dict(st.session_state.ckh_wizard_data)

        if buoc == 2:
            with st.container(border=True):
                st.subheader(T("Số tiền"))
                tien_goc = nhap_tien(
                    "Số tiền muốn gửi",
                    du_lieu_nhap.get("tien_goc", 100_000_000.0),
                    "ckh_goc",
                    muc_nhanh=[10_000_000, 50_000_000, 100_000_000, 200_000_000, 500_000_000]
                )
                ten_so = st.text_input(
                    T("Tên sổ tiết kiệm"),
                    value=du_lieu_nhap.get("ten_so") or T("Sổ tiết kiệm 12 tháng"),
                    placeholder=T("Ví dụ: Sổ tiết kiệm 12 tháng"),
                    key=f"ckh_ten_so_{st.session_state.ngon_ngu}"
                )
                st.session_state.ckh_wizard_language = st.session_state.ngon_ngu
                b_back, b_next = st.columns(2)
                with b_back:
                    quay_lai_san_pham = st.button(T("Quay lại"), key="ckh_step2_back", use_container_width=True)
                with b_next:
                    tiep_tuc_cau_hinh = st.button(T("Tiếp tục"), type="primary", key="ckh_step2_next", use_container_width=True)

            if quay_lai_san_pham:
                if tien_goc > 0:
                    du_lieu_nhap["tien_goc"] = tien_goc
                du_lieu_nhap["ten_so"] = ten_so
                st.session_state.ckh_wizard_data = du_lieu_nhap
                st.session_state.ckh_wizard_step = 1
                st.session_state.loai_gui_dang_chon = None
                st.rerun()
            if tiep_tuc_cau_hinh:
                if tien_goc <= 0:
                    st.error(T("Số tiền gửi phải lớn hơn 0."))
                elif not ten_so.strip():
                    st.error(T("Vui lòng nhập tên sổ tiết kiệm."))
                else:
                    du_lieu_nhap.update({"tien_goc": tien_goc, "ten_so": ten_so.strip()})
                    st.session_state.ckh_wizard_data = du_lieu_nhap
                    st.session_state.ckh_wizard_step = 3
                    st.rerun()

        elif buoc == 3:
            with st.container(border=True):
                st.subheader(T("Thiết lập"))
                ds_ky_han = list(LAI_SUAT_MAU)
                ky_mac_dinh = int(du_lieu_nhap.get("ky_han", 12))
                if ky_mac_dinh not in ds_ky_han:
                    ky_mac_dinh = 12
                ngon_ngu_ky_han = st.session_state.get("ngon_ngu", "vi")
                nhan_ky_han = [
                    f"{T(f'{ky} tháng')} — {LAI_SUAT_MAU[ky]:.1f}%/{T('Năm').lower()}"
                    for ky in ds_ky_han
                ]
                nhan_duoc_chon = st.selectbox(
                    T("Kỳ hạn gửi"),
                    nhan_ky_han,
                    index=ds_ky_han.index(ky_mac_dinh),
                    help=T("Tooltip kỳ hạn"),
                    key=f"ckh_ky_han_{ngon_ngu_ky_han}"
                )
                ky_han = ds_ky_han[nhan_ky_han.index(nhan_duoc_chon)]
                st.session_state.ckh_wizard_language = ngon_ngu_ky_han
                ds_cach_tra = ["Nhận lãi cuối kỳ", "Nhận lãi hàng tháng", "Tái tục cả gốc và lãi"]
                cach_mac_dinh = du_lieu_nhap.get("cach_tra_lai", ds_cach_tra[0])
                if cach_mac_dinh not in ds_cach_tra:
                    cach_mac_dinh = ds_cach_tra[0]
                nhan_cach_tra = [T(x) for x in ds_cach_tra]
                nhan_cach_duoc_chon = st.radio(
                    T("Hình thức nhận lãi"),
                    nhan_cach_tra,
                    index=ds_cach_tra.index(cach_mac_dinh),
                    key=f"ckh_cach_moi_{ngon_ngu_ky_han}"
                )
                cach_tra_lai = ds_cach_tra[nhan_cach_tra.index(nhan_cach_duoc_chon)]
                mo_ta_cach = {
                    "Nhận lãi cuối kỳ": "Giải thích cuối kỳ",
                    "Nhận lãi hàng tháng": "Giải thích hàng tháng",
                    "Tái tục cả gốc và lãi": "Giải thích tái tục",
                }[cach_tra_lai]
                st.caption(T(mo_ta_cach))

                with st.expander(T("Tùy chọn nâng cao"), expanded=LA_NANG_CAO):
                    ngay_gui = st.date_input(
                        T("Ngày gửi tiền"),
                        value=du_lieu_nhap.get("ngay_gui", date.today()),
                        key="ckh_ngay"
                    )
                    lai_mac_dinh = (
                        du_lieu_nhap.get("lai_suat", LAI_SUAT_MAU[ky_han])
                        if int(du_lieu_nhap.get("ky_han", ky_han)) == int(ky_han)
                        else LAI_SUAT_MAU[ky_han]
                    )
                    lai_suat = st.number_input(
                        T("Lãi suất năm (%)"), min_value=0.0, max_value=100.0,
                        value=float(lai_mac_dinh), step=0.1,
                        help=T("Tooltip lãi suất"),
                        key=f"ckh_ls_moi_{ky_han}"
                    )
                    ds_tan_suat = ["Hàng tháng", "Hàng quý", "6 tháng một lần", "Hàng năm"]
                    tan_mac_dinh = du_lieu_nhap.get("tan_suat", ds_tan_suat[0])
                    if tan_mac_dinh not in ds_tan_suat:
                        tan_mac_dinh = ds_tan_suat[0]
                    nhan_tan_suat = [T(x) for x in ds_tan_suat]
                    nhan_tan_suat_duoc_chon = st.selectbox(
                        T("Tần suất tái đầu tư"), nhan_tan_suat,
                        index=ds_tan_suat.index(tan_mac_dinh),
                        disabled=(cach_tra_lai != "Tái tục cả gốc và lãi"),
                        key=f"ckh_ts_moi_{ngon_ngu_ky_han}"
                    )
                    tan_suat = ds_tan_suat[nhan_tan_suat.index(nhan_tan_suat_duoc_chon)]
                    st.caption(T("Tooltip quy ước 365"))
                    if LA_NANG_CAO:
                        st.caption(T("Bảng lãi suất tham khảo"))
                        bang_du_lieu([
                            {"Kỳ hạn": f"{k} tháng", "Lãi suất năm": f"{v:.2f}%"}
                            for k, v in LAI_SUAT_MAU.items()
                        ])

                b_back, b_next = st.columns(2)
                with b_back:
                    quay_lai_tien = st.button(T("Quay lại"), key="ckh_step3_back", use_container_width=True)
                with b_next:
                    tiep_tuc_xem_truoc = st.button(T("Tiếp tục"), type="primary", key="ckh_step3_next", use_container_width=True)

            du_lieu_nhap.update({
                "ky_han": int(ky_han),
                "cach_tra_lai": cach_tra_lai,
                "ngay_gui": ngay_gui,
                "lai_suat": float(lai_suat),
                "tan_suat": tan_suat,
            })
            if quay_lai_tien:
                st.session_state.ckh_wizard_data = du_lieu_nhap
                st.session_state.ckh_wizard_step = 2
                st.rerun()
            if tiep_tuc_xem_truoc:
                if float(du_lieu_nhap.get("tien_goc", 0.0)) <= 0:
                    st.error(T("Số tiền gửi phải lớn hơn 0."))
                else:
                    st.session_state.ckh_wizard_data = du_lieu_nhap
                    st.session_state.ckh_wizard_step = 4
                    st.rerun()

        else:
            du_lieu_nhap = dict(st.session_state.ckh_wizard_data)
            tien_goc = float(du_lieu_nhap.get("tien_goc", 0.0))
            ten_so = str(du_lieu_nhap.get("ten_so", "")).strip()
            if tien_goc <= 0 or not ten_so:
                st.session_state.ckh_wizard_step = 2
                st.warning(T("Vui lòng nhập thông tin khoản gửi trước khi xem trước."))
            else:
                kq_xt = tinh_co_ky_han(
                    tien_goc,
                    float(du_lieu_nhap.get("lai_suat", LAI_SUAT_MAU[12])),
                    du_lieu_nhap.get("ngay_gui", date.today()),
                    int(du_lieu_nhap.get("ky_han", 12)),
                    du_lieu_nhap.get("cach_tra_lai", "Nhận lãi cuối kỳ"),
                    du_lieu_nhap.get("tan_suat", "Hàng tháng"),
                    ten_so=ten_so
                )
                st.session_state.so_xem_truoc = kq_xt
                tong_ngay_xt = (kq_xt["ngay_dao_han"] - kq_xt["ngay_bat_dau"]).days
                suc_mua_xt = suc_mua_sau_lam_phat(
                    kq_xt["tong_nhan"], tong_ngay_xt, LAM_PHAT_MAC_DINH
                )
                nhan_ky_xt = T(f"{kq_xt['so_thang']} tháng")
                st.subheader(T("Xem trước") if buoc == 4 else T("Xác nhận"))
                if buoc == 5:
                    st.info(T("Kiểm tra lại thông tin trước khi xác nhận tạo sổ."))

                hang_nang_cao = (
                    f'<div class="preview-row"><span>{T("Sức mua quy đổi hiện tại")} ({LAM_PHAT_MAC_DINH:.1f}%)</span>'
                    f'<span>{dinh_dang_tien(suc_mua_xt)}</span></div>'
                ) if LA_NANG_CAO else ""
                st.markdown(
                    f'<div class="preview-card">'
                    f'<div class="preview-label">{T("Tổng số tiền nhận được")}</div>'
                    f'<div class="preview-total">{dinh_dang_tien(kq_xt["tong_nhan"])}</div>'
                    f'<div class="preview-row"><span>{T("Tên sổ tiết kiệm")}</span><span>{html.escape(ten_so)}</span></div>'
                    f'<div class="preview-row"><span>{T("Tiền gốc")}</span><span>{dinh_dang_tien(kq_xt["tien_goc"])}</span></div>'
                    f'<div class="preview-row"><span>{T("Lãi suất")}</span><span>{kq_xt["lai_suat"]:.2f}% / {T("Năm").lower()}</span></div>'
                    f'<div class="preview-row"><span>{T("Kỳ hạn")}</span><span>{nhan_ky_xt}</span></div>'
                    f'<div class="preview-row"><span>{T("Hình thức nhận lãi")}</span><span>{T(kq_xt["cach_tra_lai"])}</span></div>'
                    f'<div class="preview-row"><span>{T("Tiền lãi dự kiến")}</span><span style="color:#15803D">+{dinh_dang_tien(kq_xt["tong_lai"])}</span></div>'
                    f'<div class="preview-row"><span>{T("Ngày đáo hạn")}</span><span>{kq_xt["ngay_dao_han"].strftime("%d/%m/%Y")}</span></div>'
                    f'{hang_nang_cao}'
                    f'</div>',
                    unsafe_allow_html=True
                )

                b_back, b_next = st.columns(2)
                with b_back:
                    if buoc == 4:
                        quay_lai_thiet_lap = st.button(T("Quay lại"), key="ckh_step4_back", use_container_width=True)
                    else:
                        quay_lai_xem_truoc = st.button(T("Quay lại"), key="ckh_step5_back", use_container_width=True)
                with b_next:
                    if buoc == 4:
                        tiep_tuc_xac_nhan = st.button(T("Tiếp tục"), type="primary", key="ckh_step4_next", use_container_width=True)
                    else:
                        xac_nhan_luu = st.button(T("Xác nhận lưu khoản tiết kiệm"), type="primary", key="ckh_step5_save", use_container_width=True)

                if buoc == 4 and quay_lai_thiet_lap:
                    st.session_state.ckh_wizard_step = 3
                    st.rerun()
                if buoc == 4 and tiep_tuc_xac_nhan:
                    st.session_state.ckh_wizard_step = 5
                    st.rerun()
                if buoc == 5 and quay_lai_xem_truoc:
                    st.session_state.ckh_wizard_step = 4
                    st.rerun()
                if buoc == 5 and xac_nhan_luu:
                    so_moi = dict(kq_xt)
                    so_moi["id"] = tao_id_moi()
                    st.session_state.danh_sach_so.append(so_moi)
                    st.session_state.so_xem_truoc = None
                    st.session_state.ckh_wizard_step = 1
                    st.session_state.loai_gui_dang_chon = None
                    st.session_state.trang = "Theo dõi"
                    st.session_state.thong_bao_demo = "Đã lưu sổ tiết kiệm vào danh sách!"
                    st.rerun()
    # --------------------------------------------------------
    # 3.2. TIẾT KIỆM KHÔNG KỲ HẠN (PHONG CÁCH VÍ TIỀN)
    # --------------------------------------------------------
    elif loai_dang_chon == "khong_ky_han":
        st.markdown(
            f'<div class="page-header"><div>'
            f'<div class="page-title">{T("Ví tiết kiệm không kỳ hạn")}</div>'
            f'<div class="page-sub">{T("Mô tả không kỳ hạn")}</div>'
            f'</div></div>',
            unsafe_allow_html=True
        )

        ts = st.session_state.kkh_tham_so
        for khoa_o, gia_tri_o in (("kkh_ngay", ts["ngay_bat_dau"]),
                                  ("kkh_ls", float(ts["lai_suat"])),
                                  ("kkh_so_thang", int(ts["so_thang"]))):
            if khoa_o not in st.session_state:
                st.session_state[khoa_o] = gia_tri_o

        kq = st.session_state.ket_qua_khong_ky_han

        if kq is None:
            buoc_wallet = max(2, min(int(st.session_state.wallet_wizard_step), 5))
            ve_tien_trinh_gui(buoc_wallet)
            st.caption(T("Thông tin đã lưu nháp, bạn có thể quay lại mà không mất dữ liệu."))
            du_lieu_wallet = dict(st.session_state.wallet_wizard_data)

            if buoc_wallet == 2:
                with st.container(border=True):
                    st.subheader(T("Số tiền"))
                    von_khoi_tao = nhap_tien(
                        "Số tiền ban đầu", du_lieu_wallet.get("tien_goc", ts["tien_goc"]),
                        "wallet_wizard_goc", chinh_xac=True,
                        muc_nhanh=[10_000_000, 50_000_000, 100_000_000, 200_000_000]
                    )
                    ten_vi_moi = st.text_input(
                        T("Tên ví tiết kiệm"),
                        value=du_lieu_wallet.get("ten_so") or f"Ví không kỳ hạn {len(lay_danh_sach_vi_kkh()) + 1}",
                        key="wallet_wizard_ten"
                    )
                    back, next_ = st.columns(2)
                    with back:
                        wallet_back_product = st.button(T("Quay lại"), key="wallet_step2_back", use_container_width=True)
                    with next_:
                        wallet_next_setup = st.button(T("Tiếp tục"), type="primary", key="wallet_step2_next", use_container_width=True)

                if wallet_back_product:
                    if von_khoi_tao > 0:
                        du_lieu_wallet["tien_goc"] = von_khoi_tao
                    du_lieu_wallet["ten_so"] = ten_vi_moi.strip()
                    st.session_state.wallet_wizard_data = du_lieu_wallet
                    st.session_state.wallet_wizard_step = 1
                    st.session_state.loai_gui_dang_chon = None
                    st.rerun()
                if wallet_next_setup:
                    if von_khoi_tao <= 0:
                        st.error(T("Số tiền gửi phải lớn hơn 0."))
                    elif not ten_vi_moi.strip():
                        st.error(T("Vui lòng nhập tên ví tiết kiệm."))
                    else:
                        du_lieu_wallet.update({"tien_goc": von_khoi_tao, "ten_so": ten_vi_moi.strip()})
                        st.session_state.wallet_wizard_data = du_lieu_wallet
                        st.session_state.wallet_wizard_step = 3
                        st.rerun()

            elif buoc_wallet == 3:
                with st.container(border=True):
                    st.subheader(T("Thiết lập"))
                    col_date, col_term = st.columns(2)
                    with col_date:
                        ngay_wallet = st.date_input(
                            T("Ngày bắt đầu"), value=du_lieu_wallet.get("ngay_bat_dau", ts["ngay_bat_dau"]),
                            key="wallet_wizard_ngay"
                        )
                    with col_term:
                        ky_wallet = st.number_input(
                            T("Thời gian mô phỏng (tháng)"), min_value=1, max_value=120,
                            value=int(du_lieu_wallet.get("so_thang", ts["so_thang"])),
                            step=1, key="wallet_wizard_ky"
                        )
                    with st.expander(T("Tùy chọn nâng cao"), expanded=LA_NANG_CAO):
                        lai_wallet = st.number_input(
                            T("Lãi suất năm (%)"), min_value=0.0, max_value=100.0,
                            value=float(du_lieu_wallet.get("lai_suat", ts["lai_suat"])),
                            step=0.05, key="wallet_wizard_ls", help=T("Tooltip lãi suất")
                        )
                        st.caption(T("Lãi tính theo số dư mỗi ngày (365 ngày/năm), cộng vào cuối tháng."))
                    back, next_ = st.columns(2)
                    with back:
                        wallet_back_amount = st.button(T("Quay lại"), key="wallet_step3_back", use_container_width=True)
                    with next_:
                        wallet_next_preview = st.button(T("Tiếp tục"), type="primary", key="wallet_step3_next", use_container_width=True)

                du_lieu_wallet.update({
                    "ngay_bat_dau": ngay_wallet,
                    "so_thang": int(ky_wallet),
                    "lai_suat": float(lai_wallet),
                })
                if wallet_back_amount:
                    st.session_state.wallet_wizard_data = du_lieu_wallet
                    st.session_state.wallet_wizard_step = 2
                    st.rerun()
                if wallet_next_preview:
                    if float(du_lieu_wallet.get("tien_goc", 0.0)) <= 0:
                        st.error(T("Số tiền gửi phải lớn hơn 0."))
                    else:
                        st.session_state.wallet_wizard_data = du_lieu_wallet
                        st.session_state.wallet_wizard_step = 4
                        st.rerun()

            else:
                du_lieu_wallet = dict(st.session_state.wallet_wizard_data)
                kq_wallet_preview = tinh_khong_ky_han(
                    float(du_lieu_wallet.get("tien_goc", 0.0)),
                    float(du_lieu_wallet.get("lai_suat", ts["lai_suat"])),
                    du_lieu_wallet.get("ngay_bat_dau", ts["ngay_bat_dau"]),
                    int(du_lieu_wallet.get("so_thang", ts["so_thang"])),
                    st.session_state.giao_dich,
                    st.session_state.thay_doi_lai_suat
                )
                st.subheader(T("Xem trước") if buoc_wallet == 4 else T("Xác nhận"))
                if buoc_wallet == 5:
                    st.info(T("Kiểm tra lại thông tin trước khi xác nhận tạo sổ."))
                st.markdown(
                    f'<div class="preview-card">'
                    f'<div class="preview-label">{T("Số dư cuối kỳ")}</div>'
                    f'<div class="preview-total">{dinh_dang_tien(kq_wallet_preview["so_du"])}</div>'
                    f'<div class="preview-row"><span>{T("Số tiền ban đầu")}</span><span>{dinh_dang_tien(kq_wallet_preview["tien_goc"])}</span></div>'
                    f'<div class="preview-row"><span>{T("Lãi suất năm (%)")}</span><span>{kq_wallet_preview["lai_suat"]:.2f}%</span></div>'
                    f'<div class="preview-row"><span>{T("Thời gian mô phỏng (tháng)")}</span><span>{kq_wallet_preview["so_thang"]} {T("tháng")}</span></div>'
                    f'<div class="preview-row"><span>{T("Tiền lãi dự kiến")}</span><span style="color:#15803D">+{dinh_dang_tien(kq_wallet_preview["tong_lai"])}</span></div>'
                    f'<div class="preview-row"><span>{T("Ngày bắt đầu")}</span><span>{kq_wallet_preview["ngay_bat_dau"].strftime("%d/%m/%Y")}</span></div>'
                    f'<div class="preview-row"><span>{T("Ngày kết thúc")}</span><span>{kq_wallet_preview["ngay_ket_thuc"].strftime("%d/%m/%Y")}</span></div>'
                    f'</div>',
                    unsafe_allow_html=True
                )
                back, next_ = st.columns(2)
                with back:
                    if buoc_wallet == 4:
                        wallet_back_setup = st.button(T("Quay lại"), key="wallet_step4_back", use_container_width=True)
                    else:
                        wallet_back_preview = st.button(T("Quay lại"), key="wallet_step5_back", use_container_width=True)
                with next_:
                    if buoc_wallet == 4:
                        wallet_next_confirm = st.button(T("Tiếp tục"), type="primary", key="wallet_step4_next", use_container_width=True)
                    else:
                        wallet_confirm = st.button(T("Khởi tạo ví tiết kiệm"), type="primary", key="wallet_step5_save", use_container_width=True)

                if buoc_wallet == 4 and wallet_back_setup:
                    st.session_state.wallet_wizard_step = 3
                    st.rerun()
                if buoc_wallet == 4 and wallet_next_confirm:
                    st.session_state.wallet_wizard_step = 5
                    st.rerun()
                if buoc_wallet == 5 and wallet_back_preview:
                    st.session_state.wallet_wizard_step = 4
                    st.rerun()
                if buoc_wallet == 5 and wallet_confirm:
                    try:
                        st.session_state.kkh_tham_so = {
                            "tien_goc": float(du_lieu_wallet["tien_goc"]),
                            "lai_suat": float(du_lieu_wallet["lai_suat"]),
                            "ngay_bat_dau": du_lieu_wallet["ngay_bat_dau"],
                            "so_thang": int(du_lieu_wallet["so_thang"]),
                        }
                        st.session_state.ket_qua_khong_ky_han = tinh_khong_ky_han(
                            st.session_state.kkh_tham_so["tien_goc"],
                            st.session_state.kkh_tham_so["lai_suat"],
                            st.session_state.kkh_tham_so["ngay_bat_dau"],
                            st.session_state.kkh_tham_so["so_thang"],
                            st.session_state.giao_dich,
                            st.session_state.thay_doi_lai_suat
                        )
                        st.session_state.kkh_can_tinh_lai = False
                        ma_vi_moi = tao_id_moi()
                        ds_vi = st.session_state.setdefault("danh_sach_vi_kkh", [])
                        st.session_state.kkh_hien_tai_id = ma_vi_moi
                        ds_vi.append(dong_goi_vi_kkh(
                            ma_vi_moi,
                            du_lieu_wallet.get("ten_so", f"Ví không kỳ hạn {len(ds_vi) + 1}"),
                            st.session_state.ket_qua_khong_ky_han
                        ))
                        st.session_state.wallet_wizard_step = 1
                        st.session_state.loai_gui_dang_chon = None
                        st.session_state.trang = "Theo dõi"
                        st.session_state.thong_bao_demo = "Đã lưu sổ tiết kiệm vào danh sách!"
                        st.rerun()
                    except ValueError as loi:
                        st.error(str(loi))
        else:
            c_back, c_new_wallet, _ = st.columns([1.4, 1.8, 2.2])
            with c_back:
                st.button(
                    T("← Chọn hình thức khác"), key="back_from_kkh",
                    on_click=chon_trang, args=("Gửi tiết kiệm", None),
                    use_container_width=True
                )
            with c_new_wallet:
                st.button(T("+ Tạo ví không kỳ hạn mới"), key="btn_new_kkh_manager",
                          on_click=bat_dau_tao_vi_kkh, use_container_width=True)
            tong_da_gui = kq["tien_goc"] + kq["tong_gui_them"]
            # Thẻ số dư ví nổi bật
            st.markdown(
                f"""
                <div class="hero-balance">
                    <div class="hero-balance-content">
                        <div class="hero-title">{T("Số dư hiện tại")}</div>
                        <div class="hero-amount">{dinh_dang_tien(kq["so_du"])}</div>
                        <div class="hero-sub-row">
                            <div>{icon("coins", 15)} {T("Tổng tiền đã gửi")}: <b>{dinh_dang_tien(tong_da_gui)}</b></div>
                            <div>{icon("arrow-right-left", 15)} {T("Tổng tiền đã rút")}: <b>{dinh_dang_tien(kq["tong_rut"])}</b></div>
                            <div>{icon("percent", 15)} {T("Tiền lãi tích lũy")}: <b>+{dinh_dang_tien(kq["tong_lai"])}</b></div>
                        </div>
                    </div>
                </div>
                """,
                unsafe_allow_html=True
            )

            # 2 nút thao tác nổi bật: Gửi thêm tiền | Rút tiền
            b_gui, b_rut = st.columns(2, gap="medium")
            with b_gui:
                if st.button(T("+ Gửi thêm tiền"), type="primary", key="btn_open_gui", use_container_width=True):
                    st.session_state.kkh_hanh_dong = None if st.session_state.kkh_hanh_dong == "Gửi tiền" else "Gửi tiền"
            with b_rut:
                if st.button(T("− Rút tiền"), key="btn_open_rut", use_container_width=True):
                    st.session_state.kkh_hanh_dong = None if st.session_state.kkh_hanh_dong == "Rút tiền" else "Rút tiền"

            ngay_bd = ts["ngay_bat_dau"]
            ngay_kt = them_thang(ngay_bd, int(ts["so_thang"]))
            ngay_mac_dinh_gd = min(max(date.today(), ngay_bd), ngay_kt - timedelta(days=1))

            if st.session_state.kkh_hanh_dong in ("Gửi tiền", "Rút tiền"):
                loai_gd = st.session_state.kkh_hanh_dong
                with st.container(border=True):
                    st.markdown(f"**{T('+ Gửi thêm tiền') if loai_gd == 'Gửi tiền' else T('− Rút tiền')}**")
                    g1, g2 = st.columns([1.4, 1], gap="medium")
                    with g1:
                        so_vnd = nhap_tien(
                            "Số tiền giao dịch", 5_000_000, f"kkh_quick_{loai_gd}",
                            muc_nhanh=[1_000_000, 5_000_000, 10_000_000, 20_000_000]
                        )
                    with g2:
                        ngay_gd = st.date_input(
                            T("Ngày giao dịch"),
                            value=ngay_mac_dinh_gd,
                            min_value=ngay_bd,
                            max_value=ngay_kt - timedelta(days=1),
                            key=f"kkh_quick_ngay_{loai_gd}"
                        )
                        st.write("")
                        if st.button(T("Xác nhận giao dịch"), type="primary", key="btn_exec_gd", use_container_width=True):
                            if not ngay_bd <= ngay_gd < ngay_kt:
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
                                    dong_bo_vi_kkh_hien_tai()
                                    st.session_state.kkh_hanh_dong = None
                                    st.session_state.thong_bao_demo = f"{T('Đã thêm:')} {T(loai_gd)} {dinh_dang_tien(so_vnd)}"
                                    st.rerun()

            # Lịch sử giao dịch trực quan ngay dưới ví
            st.markdown(f'<div class="section-title">{T("Lịch sử giao dịch")}</div>', unsafe_allow_html=True)
            if kq["lich_gd_chi_tiet"]:
                bang_du_lieu([{
                    "Ngày": gd["ngay"].strftime("%d/%m/%Y"),
                    "Loại giao dịch": ("+ " if gd["loai"] == "Gửi tiền" else "− ") + T(gd["loai"]),
                    "Số tiền": dinh_dang_tien(gd["so_tien"]),
                    "Số dư sau giao dịch": dinh_dang_tien(gd["so_du_sau"]),
                } for gd in sorted(kq["lich_gd_chi_tiet"], key=lambda x: x["ngay"], reverse=True)])
            else:
                st.caption(T("Chưa có giao dịch nào."))

            # Thiết lập nâng cao về lãi suất, ngày hiệu lực & phương pháp tính lãi (thu gọn mặc định)
            with st.expander(T("Thiết lập nâng cao & Lãi suất"), expanded=LA_NANG_CAO):
                st.caption(T("Lãi tính theo số dư mỗi ngày (365 ngày/năm), cộng vào cuối tháng."))
                a, b = st.columns(2, gap="large")
                with a:
                    tien_goc_s = nhap_tien("Số tiền ban đầu", ts["tien_goc"], "kkh_goc", chinh_xac=True)
                    ngay_gui_s = st.date_input(T("Ngày bắt đầu"), key="kkh_ngay")
                with b:
                    lai_suat_s = st.number_input(
                        T("Lãi suất năm (%)"), min_value=0.0, max_value=100.0,
                        step=0.05, key="kkh_ls"
                    )
                    so_thang_s = st.number_input(
                        T("Thời gian mô phỏng (tháng)"), min_value=1, max_value=120,
                        key="kkh_so_thang"
                    )

                st.session_state.kkh_tham_so = {
                    "tien_goc": tien_goc_s if tien_goc_s > 0 else ts["tien_goc"],
                    "lai_suat": lai_suat_s,
                    "ngay_bat_dau": ngay_gui_s,
                    "so_thang": int(so_thang_s),
                }
                ngay_kt_moi = them_thang(ngay_gui_s, int(so_thang_s))
                gd_ngoai = [g for g in st.session_state.giao_dich if not (ngay_gui_s <= g["ngay"] < ngay_kt_moi)]
                if gd_ngoai:
                    st.warning(f"{len(gd_ngoai)} {T('giao dịch đang nằm ngoài thời gian mô phỏng mới và sẽ không được tính.')}")

                st.session_state.kkh_can_tinh_lai = (
                    tien_goc_s <= 0
                    or abs(kq["tien_goc"] - float(tien_goc_s)) > 0.5
                    or abs(kq["lai_suat"] - float(lai_suat_s)) > 1e-9
                    or kq["ngay_bat_dau"] != ngay_gui_s
                    or int(kq["so_thang"]) != int(so_thang_s)
                )
                dong_bo_vi_kkh_hien_tai()
                if st.session_state.kkh_can_tinh_lai:
                    st.warning(T("Thông số đã thay đổi. Vui lòng tính toán lại để cập nhật kết quả."))

                if st.button(T("Cập nhật tính toán ví"), type="primary", key="btn_recalc_kkh"):
                    if tien_goc_s <= 0:
                        st.error(T("Số tiền gửi phải lớn hơn 0."))
                    else:
                        try:
                            st.session_state.ket_qua_khong_ky_han = tinh_khong_ky_han(
                                tien_goc_s, lai_suat_s, ngay_gui_s, int(so_thang_s),
                                st.session_state.giao_dich, st.session_state.thay_doi_lai_suat
                            )
                            st.session_state.kkh_can_tinh_lai = False
                            dong_bo_vi_kkh_hien_tai()
                            st.rerun()
                        except ValueError as loi:
                            st.error(str(loi))

                st.divider()
                st.markdown(f"**{T('Điều chỉnh lãi suất')}**")
                with st.form("form_doi_lai_suat", clear_on_submit=True):
                    dl1, dl2 = st.columns(2)
                    with dl1:
                        ngay_ap_dung = st.date_input(
                            T("Ngày bắt đầu áp dụng"),
                            value=min(ngay_gui_s + timedelta(days=30), ngay_kt_moi - timedelta(days=1))
                        )
                    with dl2:
                        lai_moi = st.number_input(
                            T("Lãi suất mới (%/năm)"), min_value=0.0, max_value=100.0, value=0.75, step=0.05
                        )
                    if st.form_submit_button(T("Thêm thay đổi lãi suất")):
                        if not ngay_gui_s <= ngay_ap_dung < ngay_kt_moi:
                            st.error(T("Ngày áp dụng nằm ngoài thời gian mô phỏng."))
                        else:
                            st.session_state.thay_doi_lai_suat.append({"ngay": ngay_ap_dung, "lai_suat": lai_moi})
                            dong_bo_kkh()
                            dong_bo_vi_kkh_hien_tai()
                            st.success(T("Đã thêm thay đổi lãi suất."))

                if st.session_state.thay_doi_lai_suat:
                    bang_du_lieu([{
                        "Ngày hiệu lực": x["ngay"].strftime("%d/%m/%Y"),
                        "Lãi suất mới": f'{x["lai_suat"]:.2f}%'
                    } for x in sorted(st.session_state.thay_doi_lai_suat, key=lambda x: x["ngay"])])
                    if nut_xoa_co_xac_nhan("del_all_rates", "Xóa toàn bộ thay đổi lãi suất"):
                        st.session_state.thay_doi_lai_suat = []
                        dong_bo_kkh()
                        dong_bo_vi_kkh_hien_tai()
                        st.rerun()

                if LA_NANG_CAO and not st.session_state.kkh_can_tinh_lai:
                    st.divider()
                    st.markdown(f"**{T('Biểu đồ biến động số dư')} ({MA_TIEN})**")
                    cot_x = T("Mốc thời gian")
                    cot_y = f"{T('Số dư')} ({MA_TIEN})"
                    st.line_chart(
                        {
                            cot_x: [moc_thoi_gian(d) for d, _ in kq["chuoi_thoi_gian"]],
                            cot_y: [quy_doi(v) for _, v in kq["chuoi_thoi_gian"]],
                        },
                        x=cot_x, y=cot_y, color=MAU_BIEU_DO, height=230
                    )
                    st.markdown(f"**{T('Bảng tổng hợp lãi theo tháng')}**")
                    bang_du_lieu(doi_bang(kq["lich_thang"], [
                        "Tiền gửi", "Tiền rút", "Lãi phát sinh", "Lãi đã cộng", "Số dư cuối tháng"
                    ]))
                    with st.expander(T("Xem chi tiết từng ngày"), expanded=False):
                        bang_du_lieu(doi_bang(kq["lich_ngay"], [
                            "Số dư đầu ngày", "Tiền gửi", "Tiền rút",
                            "Lãi trong ngày", "Lãi được cộng", "Số dư cuối ngày"
                        ]))

    # --------------------------------------------------------
    # 3.3. TIẾT KIỆM TÍCH LŨY (WIZARD HƯỚNG DẪN 5 BƯỚC)
    # --------------------------------------------------------
    elif loai_dang_chon == "tich_luy":
        st.markdown(
            f'<div class="page-header"><div>'
            f'<div class="page-title">{T("Tiết kiệm tích lũy")}</div>'
            f'<div class="page-sub">{T("Mô tả tích lũy")}</div>'
            f'</div></div>',
            unsafe_allow_html=True
        )

        buoc_tl = max(2, min(int(st.session_state.tl_wizard_step), 5))
        ve_tien_trinh_gui(buoc_tl)
        st.caption(T("Thông tin đã lưu nháp, bạn có thể quay lại mà không mất dữ liệu."))
        du_lieu_tl = dict(st.session_state.tl_wizard_data)

        if buoc_tl == 2:
            with st.container(border=True):
                st.subheader(T("Số tiền"))
                von_dau_tl = nhap_tien(
                    "Số tiền góp ban đầu", du_lieu_tl.get("von_ban_dau", 10_000_000),
                    "tl_wizard_von_dau", cho_phep_0=True,
                    muc_nhanh=[5_000_000, 10_000_000, 20_000_000, 50_000_000]
                )
                gop_thang_tl = nhap_tien(
                    "Số tiền góp định kỳ mỗi tháng", du_lieu_tl.get("gop_hang_thang", 3_000_000),
                    "tl_wizard_gop_thang", cho_phep_0=True,
                    muc_nhanh=[1_000_000, 3_000_000, 5_000_000, 10_000_000]
                )
                ten_tl = st.text_input(
                    T("Tên sổ tích lũy"),
                    value=du_lieu_tl.get("ten_so") or T("Tiết kiệm tích lũy"),
                    key="tl_wizard_name"
                )
                back, next_ = st.columns(2)
                with back:
                    tl_back_product = st.button(T("Quay lại"), key="tl_step2_back", use_container_width=True)
                with next_:
                    tl_next_setup = st.button(T("Tiếp tục"), type="primary", key="tl_step2_next", use_container_width=True)

            if tl_back_product:
                du_lieu_tl.update({
                    "von_ban_dau": von_dau_tl,
                    "gop_hang_thang": gop_thang_tl,
                    "ten_so": ten_tl.strip(),
                })
                st.session_state.tl_wizard_data = du_lieu_tl
                st.session_state.tl_wizard_step = 1
                st.session_state.loai_gui_dang_chon = None
                st.rerun()
            if tl_next_setup:
                if von_dau_tl <= 0 and gop_thang_tl <= 0:
                    st.error(T("Số tiền khởi điểm hoặc khoản góp hàng tháng phải lớn hơn 0."))
                elif not ten_tl.strip():
                    st.error(T("Vui lòng nhập tên sổ tiết kiệm."))
                else:
                    du_lieu_tl.update({
                        "von_ban_dau": von_dau_tl,
                        "gop_hang_thang": gop_thang_tl,
                        "ten_so": ten_tl.strip(),
                    })
                    st.session_state.tl_wizard_data = du_lieu_tl
                    st.session_state.tl_wizard_step = 3
                    st.rerun()

        elif buoc_tl == 3:
            with st.container(border=True):
                st.subheader(T("Thiết lập"))
                ky_han_tl = [3, 6, 9, 12, 18, 24, 36, 48, 60]
                ky_mac_dinh_tl = int(du_lieu_tl.get("so_thang", 12))
                if ky_mac_dinh_tl not in ky_han_tl:
                    ky_mac_dinh_tl = 12
                c_term, c_rate = st.columns(2)
                with c_term:
                    ky_tl = st.selectbox(
                        T("Thời gian tiết kiệm"), ky_han_tl,
                        index=ky_han_tl.index(ky_mac_dinh_tl),
                        format_func=lambda x: T(f"{x} tháng"), key="tl_wizard_months"
                    )
                with c_rate:
                    ls_tl = st.number_input(
                        T("Lãi suất năm (%)"), min_value=0.0, max_value=100.0,
                        value=float(du_lieu_tl.get("lai_suat", 5.4)), step=0.1,
                        help=T("Tooltip lãi suất"), key="tl_wizard_rate"
                    )
                thoi_diem_tl = st.radio(
                    T("Thời điểm góp tiền"), ["Góp đầu tháng", "Góp cuối tháng"],
                    format_func=T, horizontal=True, index=0 if du_lieu_tl.get("thoi_diem_gop") == "Góp đầu tháng" else 1,
                    key="tl_wizard_timing"
                )
                with st.expander(T("Tùy chọn nâng cao"), expanded=LA_NANG_CAO):
                    ngay_tl = st.date_input(
                        T("Ngày bắt đầu"), value=du_lieu_tl.get("ngay_bat_dau", date.today()),
                        key="tl_wizard_date"
                    )
                    st.caption(f"**{T('Cách tính lãi tích lũy')}:** {T('Giải thích tích lũy')}")
                back, next_ = st.columns(2)
                with back:
                    tl_back_amount = st.button(T("Quay lại"), key="tl_step3_back", use_container_width=True)
                with next_:
                    tl_next_preview = st.button(T("Tiếp tục"), type="primary", key="tl_step3_next", use_container_width=True)

            du_lieu_tl.update({
                "so_thang": int(ky_tl),
                "lai_suat": float(ls_tl),
                "thoi_diem_gop": thoi_diem_tl,
                "ngay_bat_dau": ngay_tl,
            })
            st.session_state.tl_wizard_data = du_lieu_tl
            if tl_back_amount:
                st.session_state.tl_wizard_step = 2
                st.rerun()
            if tl_next_preview:
                if float(du_lieu_tl.get("von_ban_dau", 0.0)) <= 0 and float(du_lieu_tl.get("gop_hang_thang", 0.0)) <= 0:
                    st.error(T("Số tiền khởi điểm hoặc khoản góp hàng tháng phải lớn hơn 0."))
                else:
                    st.session_state.tl_wizard_step = 4
                    st.rerun()

        else:
            du_lieu_tl = dict(st.session_state.tl_wizard_data)
            von_dau_tl = float(du_lieu_tl.get("von_ban_dau", 0.0))
            gop_thang_tl = float(du_lieu_tl.get("gop_hang_thang", 0.0))
            if von_dau_tl <= 0 and gop_thang_tl <= 0:
                st.warning(T("Số tiền khởi điểm hoặc khoản góp hàng tháng phải lớn hơn 0."))
                st.session_state.tl_wizard_step = 2
            else:
                kq_tl = tinh_tich_luy(
                    von_dau_tl, gop_thang_tl, float(du_lieu_tl.get("lai_suat", 5.4)),
                    du_lieu_tl.get("ngay_bat_dau", date.today()), int(du_lieu_tl.get("so_thang", 12)),
                    thoi_diem_gop=du_lieu_tl.get("thoi_diem_gop", "Góp đầu tháng"),
                    ten_so=str(du_lieu_tl.get("ten_so", "")).strip()
                )
                st.session_state.tl_xem_truoc = kq_tl
                st.subheader(T("Xem trước") if buoc_tl == 4 else T("Xác nhận"))
                if buoc_tl == 5:
                    st.info(T("Kiểm tra lại thông tin trước khi xác nhận tạo sổ."))
                st.markdown(
                    f'<div class="preview-card">'
                    f'<div class="preview-label">{T("Số dư cuối kỳ")}</div>'
                    f'<div class="preview-total">{dinh_dang_tien(kq_tl["so_du_cuoi_ky"])}</div>'
                    f'<div class="preview-row"><span>{T("Tên sổ tích lũy")}</span><span>{html.escape(kq_tl["ten_so"])}</span></div>'
                    f'<div class="preview-row"><span>{T("Số tiền góp ban đầu")}</span><span>{dinh_dang_tien(kq_tl["von_ban_dau"])}</span></div>'
                    f'<div class="preview-row"><span>{T("Số tiền góp định kỳ mỗi tháng")}</span><span>{dinh_dang_tien(kq_tl["gop_hang_thang"])}</span></div>'
                    f'<div class="preview-row"><span>{T("Tổng vốn đã góp")}</span><span>{dinh_dang_tien(kq_tl["tong_von_gop"])}</span></div>'
                    f'<div class="preview-row"><span>{T("Lãi suất năm (%)")}</span><span>{kq_tl["lai_suat"]:.2f}%</span></div>'
                    f'<div class="preview-row"><span>{T("Thời điểm góp tiền")}</span><span>{T(kq_tl["thoi_diem_gop"])}</span></div>'
                    f'<div class="preview-row"><span>{T("Tiền lãi dự kiến")}</span><span style="color:#15803D">+{dinh_dang_tien(kq_tl["tong_lai"])}</span></div>'
                    f'<div class="preview-row"><span>{T("Ngày đáo hạn")}</span><span>{kq_tl["ngay_dao_han"].strftime("%d/%m/%Y")}</span></div>'
                    f'</div>',
                    unsafe_allow_html=True
                )
                if buoc_tl == 4 and LA_NANG_CAO:
                    with st.expander(T("Lịch gửi góp chi tiết"), expanded=False):
                        bang_du_lieu(doi_bang(
                            kq_tl["bang_lich"],
                            ["Số dư đầu kỳ", "Tiền góp", "Tiền lãi", "Số dư cuối kỳ"]
                        ))
                back, next_ = st.columns(2)
                with back:
                    if buoc_tl == 4:
                        tl_back_setup = st.button(T("Quay lại"), key="tl_step4_back", use_container_width=True)
                    else:
                        tl_back_preview = st.button(T("Quay lại"), key="tl_step5_back", use_container_width=True)
                with next_:
                    if buoc_tl == 4:
                        tl_next_confirm = st.button(T("Tiếp tục"), type="primary", key="tl_step4_next", use_container_width=True)
                    else:
                        tl_confirm = st.button(T("Xác nhận lưu khoản tiết kiệm"), type="primary", key="tl_step5_save", use_container_width=True)

                if buoc_tl == 4 and tl_back_setup:
                    st.session_state.tl_wizard_step = 3
                    st.rerun()
                if buoc_tl == 4 and tl_next_confirm:
                    st.session_state.tl_wizard_step = 5
                    st.rerun()
                if buoc_tl == 5 and tl_back_preview:
                    st.session_state.tl_wizard_step = 4
                    st.rerun()
                if buoc_tl == 5 and tl_confirm:
                    tl_luu = dict(kq_tl)
                    tl_luu["id"] = tao_id_moi()
                    st.session_state.danh_sach_tich_luy.append(tl_luu)
                    st.session_state.tl_xem_truoc = None
                    st.session_state.tl_wizard_step = 1
                    st.session_state.loai_gui_dang_chon = None
                    st.session_state.trang = "Theo dõi"
                    st.session_state.thong_bao_demo = "Đã lưu sổ tích lũy vào danh sách!"
                    st.rerun()


# ============================================================
# C. KẾ HOẠCH TÀI CHÍNH (MỤC TIÊU + TÍNH TIỀN GÓP + CD LADDER)
# ============================================================

elif trang == "Kế hoạch tài chính":

    st.markdown(
        f'<div class="page-header"><div>'
        f'<div class="page-title">{T("Kế hoạch tài chính")}</div>'
        f'<div class="page-sub">{T("Đặt mục tiêu, ước tính khoản góp hàng tháng hoặc chia vốn thành nhiều kỳ hạn.")}</div>'
        f'</div></div>',
        unsafe_allow_html=True
    )

    tab_mt, tab_tinh_gop, tab_cd = st.tabs([
        T("Mục tiêu tiết kiệm"),
        T("Tính toán số tiền cần góp mỗi tháng"),
        T("Tiết kiệm bậc thang (CD Ladder)"),
    ], on_change="rerun", key="ke_hoach_tabs")

    # ---- TAB 1: MỤC TIÊU TIẾT KIỆM (GOAL CARDS + NÚT + TẠO MỤC TIÊU) ----
    with tab_mt:
        ds_mt = st.session_state.danh_sach_muc_tieu
        h_l, h_r = st.columns([3.2, 1.3])
        with h_l:
            st.info(T("Giả định mục tiêu"))
        with h_r:
            nhan_toggle = T("Đóng biểu mẫu") if st.session_state.mt_mo_form_tao else T("+ Tạo mục tiêu")
            if st.button(nhan_toggle, type="primary" if not st.session_state.mt_mo_form_tao else "secondary",
                         key="btn_toggle_mt_form", use_container_width=True):
                st.session_state.mt_mo_form_tao = not st.session_state.mt_mo_form_tao
                st.rerun()

        if st.session_state.mt_mo_form_tao:
            with st.container(border=True):
                st.subheader(T("+ Tạo mục tiêu"))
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
                        "Số tiền hiện có", 50_000_000, "mt_hien_tai", cho_phep_0=True,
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
                if st.button(T("Lưu mục tiêu tiết kiệm"), type="primary", key="btn_save_mt"):
                    if not ten_mt.strip():
                        st.error(T("Vui lòng nhập tên mục tiêu."))
                    elif muc_tieu <= 0:
                        st.error(T("Mục tiêu phải lớn hơn 0."))
                    else:
                        kq_mt = tinh_muc_tieu(muc_tieu, hien_tai, hang_thang, lai_suat, thoi_diem)
                        kq_mt.update({"id": tao_id_moi(), "ten": ten_mt.strip()})
                        st.session_state.danh_sach_muc_tieu.append(kq_mt)
                        st.session_state.mt_mo_form_tao = False
                        st.session_state.thong_bao_demo = "Đã thêm mục tiêu tiết kiệm!"
                        st.rerun()

        if not ds_mt:
            st.markdown(
                f'<div class="empty-box">'
                f'<div class="empty-icon">{icon("target", 26)}</div>'
                f'<div class="empty-title">{T("Chưa có mục tiêu tiết kiệm nào.")}</div>'
                f'<div class="empty-text">{T("Giả định mục tiêu")}</div>'
                f'</div>',
                unsafe_allow_html=True
            )
        else:
            # Goal Cards 2 cột trực quan
            for i in range(0, len(ds_mt), 2):
                cols = st.columns(2, gap="medium")
                for cot, mt in zip(cols, ds_mt[i:i + 2]):
                    with cot:
                        with st.container(border=True):
                            tt_mt = "Đã đạt mục tiêu" if mt["hien_tai"] >= mt["muc_tieu"] else "Đang tích lũy"
                            tg_du_kien = T(f"{mt['so_thang']} tháng") if mt["dat_muc_tieu"] else "—"
                            st.markdown(
                                f'<div class="goal-header">'
                                f'<span class="goal-name">{html.escape(T(mt["ten"]))}</span>'
                                f'{badge_trang_thai(tt_mt)}'
                                f'</div>',
                                unsafe_allow_html=True
                            )
                            st.progress(min(mt["phan_tram"] / 100.0, 1.0))
                            st.markdown(
                                f'<div class="book-grid">'
                                f'<div><div class="book-k">{T("Số tiền hiện có")}</div><div class="book-v">{dinh_dang_tien(mt["hien_tai"])}</div></div>'
                                f'<div><div class="book-k">{T("Số tiền mục tiêu")}</div><div class="book-v">{dinh_dang_tien(mt["muc_tieu"])}</div></div>'
                                f'<div><div class="book-k">{T("Hoàn thành")}</div><div class="book-v book-v-green">{mt["phan_tram"]:.1f}%</div></div>'
                                f'</div>'
                                f'<div class="book-foot">'
                                f'<span>{T("Số tiền còn thiếu")}: <b>{dinh_dang_tien(mt["con_thieu"])}</b></span>'
                                f'<span>{T("Thời gian dự kiến")}: <b>{tg_du_kien}</b></span>'
                                f'</div>',
                                unsafe_allow_html=True
                            )

            # Nạp thêm nhanh vào mục tiêu
            with st.expander(T("Nạp thêm nhanh vào mục tiêu"), expanded=False):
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
                if st.button(T("+ Nạp thêm vào mục tiêu"), type="primary", key="btn_topup_mt"):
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

            # Chỉnh sửa, xóa (có xác nhận) & kế hoạch chi tiết
            with st.expander(T("Chỉnh sửa hoặc xem kế hoạch chi tiết"), expanded=LA_NANG_CAO):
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
                    ht_s = nhap_tien("Số tiền hiện có", mt_ht["hien_tai"], f"sua_mt_ht_{id_mt_s}", cho_phep_0=True, chinh_xac=True)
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
                    if nut_xoa_co_xac_nhan(f"del_mt_{id_mt_s}", "Xóa mục tiêu này"):
                        st.session_state.danh_sach_muc_tieu = [m for m in ds_mt if m["id"] != id_mt_s]
                        st.rerun()

                st.divider()
                if mt_ht["hien_tai"] >= mt_ht["muc_tieu"]:
                    st.success(T("Bạn đã đạt mục tiêu tiết kiệm!"))
                elif mt_ht["dat_muc_tieu"]:
                    st.success(f"{T('Dự kiến đạt mục tiêu sau')} {T(str(mt_ht['so_thang']) + ' tháng')}.")
                else:
                    st.warning(T("Chưa thể đạt mục tiêu với kế hoạch này."))

                if tab_mt.open:
                    cot_x = T("Tháng")
                    cot_y = f"{T('Tổng số dư')} ({MA_TIEN})"
                    st.line_chart(
                        {
                            cot_x: list(range(len(mt_ht["bieu_do"]))),
                            cot_y: [quy_doi(v) for v in mt_ht["bieu_do"]],
                        },
                        x=cot_x, y=cot_y, color=MAU_BIEU_DO, height=230
                    )
                    if LA_NANG_CAO:
                        suc_mua_mt = suc_mua_sau_lam_phat(mt_ht["so_du"], mt_ht["so_thang"] * 30.4375, LAM_PHAT_MAC_DINH)
                        st.caption(
                            f"**{T('Sức mua quy đổi hiện tại')}:** {dinh_dang_tien(suc_mua_mt)} "
                            f"({T('ước tính theo lạm phát')} {LAM_PHAT_MAC_DINH:.1f}%)"
                        )
                        bang_du_lieu(doi_bang(mt_ht["lich"], ["Tiền góp", "Tiền lãi", "Tổng số dư"]))

    # ---- TAB 2: TÍNH TOÁN SỐ TIỀN CẦN GÓP MỖI THÁNG ----
    with tab_tinh_gop:
        with st.container(border=True):
            st.subheader(T("Thiết lập"))
            st.caption(T("Chỉnh các thông số bên dưới để xem kết quả mô phỏng."))
            c1, c2 = st.columns(2, gap="large")
            with c1:
                tg_muc_tieu = nhap_tien(
                    "Số tiền mục tiêu", 100_000_000, "pmt_mt",
                    muc_nhanh=[50_000_000, 100_000_000, 200_000_000, 500_000_000]
                )
                tg_hien_co = nhap_tien(
                    "Số tiền hiện có", 10_000_000, "pmt_ht", cho_phep_0=True,
                    muc_nhanh=[0, 10_000_000, 50_000_000]
                )
            with c2:
                tg_thang = st.number_input(
                    T("Thời hạn mong muốn (tháng)"), min_value=1, max_value=360, value=24, step=1, key="pmt_thang"
                )
                tg_ls = st.number_input(
                    T("Lợi suất kỳ vọng (%/năm)"), min_value=0.0, max_value=100.0, value=5.5, step=0.1, key="pmt_ls"
                )
                tg_td = st.selectbox(
                    T("Thời điểm góp tiền"), ["Góp cuối tháng", "Góp đầu tháng"],
                    format_func=T, key="pmt_td"
                )

        if tg_muc_tieu > 0:
            pmt = tinh_gop_hang_thang_can_thiet(tg_muc_tieu, tg_hien_co, int(tg_thang), tg_ls, tg_td)
            tong_tu_gop = tg_hien_co + pmt * int(tg_thang)
            lai_uoc_tinh = max(tg_muc_tieu - tong_tu_gop, 0.0)
            with st.container(border=True):
                st.subheader(T("Kết quả mô phỏng"))
                the_chi_so([
                    ("Số tiền cần góp mỗi tháng", dinh_dang_tien(pmt)),
                    ("Tổng vốn đã góp", dinh_dang_tien(tong_tu_gop)),
                    ("Tiền lãi dự kiến", f"+{dinh_dang_tien(lai_uoc_tinh)}"),
                ])
            ten_nhanh = st.text_input(
                T("Tên mục tiêu"), value=T("Quỹ dự phòng khẩn cấp"),
                placeholder=T("Ví dụ: Quỹ mua xe, Du lịch"),
                key=f"pmt_ten_{st.session_state.ngon_ngu}"
            )
            if st.button(T("Lưu nhanh thành mục tiêu"), type="primary", key="btn_save_pmt_goal"):
                if not ten_nhanh.strip():
                    st.error(T("Vui lòng nhập tên mục tiêu."))
                else:
                    kq_pmt = tinh_muc_tieu(tg_muc_tieu, tg_hien_co, round(pmt, 2), tg_ls, tg_td)
                    kq_pmt.update({"id": tao_id_moi(), "ten": ten_nhanh.strip()})
                    st.session_state.danh_sach_muc_tieu.append(kq_pmt)
                    st.session_state.thong_bao_demo = "Đã thêm mục tiêu tiết kiệm!"
                    st.rerun()

    # ---- TAB 3: CD LADDER / TIẾT KIỆM BẬC THANG ----
    with tab_cd:
        with st.container(border=True):
            st.subheader(T("Thiết lập"))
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

        if tab_cd.open and len(ds_ky_cd) < 2:
            st.warning(T("Vui lòng chọn ít nhất 2 kỳ hạn để tạo bậc thang."))
        elif tab_cd.open and von_cd > 0:
            kq_cd = tinh_bac_thang_ky_han(von_cd, ngay_cd, ds_ky_cd, cach_cd)
            with st.container(border=True):
                st.subheader(T("Kết quả mô phỏng"))
                the_chi_so([
                    ("Số bậc kỳ hạn", str(kq_cd["so_bac"])),
                    ("Lãi suất TB gia quyền", f"{kq_cd['lai_suat_tb']:.2f}%"),
                    ("Chênh lệch lãi suất so với kỳ hạn ngắn nhất", f"+{kq_cd['chenh_lai_suat']:.2f}%"),
                    ("Tiền lãi dự kiến", dinh_dang_tien(kq_cd["tong_lai"])),
                ])

            st.subheader(T("Phân bổ chi tiết từng bậc"))
            bang_du_lieu([
                {
                    "Bậc": f"#{i}",
                    "Kỳ hạn": f"{s['so_thang']} tháng",
                    "Lãi suất năm": f"{s['lai_suat']:.2f}%",
                    "Tiền gốc": dinh_dang_tien(s["tien_goc"]),
                    "Ngày đáo hạn": s["ngay_dao_han"].strftime("%d/%m/%Y"),
                    "Tiền lãi dự kiến": dinh_dang_tien(s["tong_lai"]),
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
                    x=cot_x, y=cot_y, color=MAU_BIEU_DO, height=230
                )

            if st.button(T("Tạo toàn bộ sổ bậc thang vào danh mục"), type="primary", use_container_width=True):
                for s in kq_cd["cac_so"]:
                    so_luu = dict(s)
                    so_luu["id"] = tao_id_moi()
                    st.session_state.danh_sach_so.append(so_luu)
                st.session_state.thong_bao_demo = "Đã tạo toàn bộ sổ bậc thang vào danh sách sổ có kỳ hạn!"
                st.rerun()


# ============================================================
# D. THEO DÕI (LỊCH ĐÁO HẠN, DANH SÁCH SỔ, LỊCH SỬ GIAO DỊCH)
# ============================================================

elif trang == "Theo dõi":

    st.markdown(
        f'<div class="page-header"><div>'
        f'<div class="page-title">{T("Theo dõi")}</div>'
        f'<div class="page-sub">{T("Xem sổ sắp đến hạn, quản lý khoản tiết kiệm và xem lại giao dịch.")}</div>'
        f'</div></div>',
        unsafe_allow_html=True
    )

    tab_dh, tab_ds, tab_gd = st.tabs([
        T("Lịch đáo hạn"),
        T("Danh sách sổ tiết kiệm"),
        T("Lịch sử giao dịch"),
    ], on_change="rerun", key="theo_doi_tabs")

    ds_so = st.session_state.danh_sach_so
    ds_tl = st.session_state.danh_sach_tich_luy
    ds_kkh = lay_danh_sach_vi_kkh()
    kkh = tong_hop_ket_qua_kkh(ds_kkh)

    # ---- TAB 1: LỊCH ĐÁO HẠN ----
    with tab_dh:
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
            for s in ds_so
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
            for s in ds_tl
        ]

        if not ds_gop:
            if ds_kkh:
                st.info(T("Ví không kỳ hạn không có ngày đáo hạn; thông tin ví được hiển thị bên dưới."))
            else:
                st.markdown(
                    f'<div class="empty-box">'
                    f'<div class="empty-icon">{icon("calendar-days", 26)}</div>'
                    f'<div class="empty-title">{T("Chưa có sổ tiết kiệm nào được lưu.")}</div>'
                    f'</div>',
                    unsafe_allow_html=True
                )
            _, c_b1, c_b2, _ = st.columns([1.2, 1.5, 1.5, 1.2])
            with c_b1:
                st.button(
                    T("+ Gửi tiết kiệm ngay"), type="primary", key="td_go_save",
                    on_click=chon_trang, args=("Gửi tiết kiệm", None), use_container_width=True
                )
            with c_b2:
                st.button(
                    T("Nạp dữ liệu mẫu"), key="demo_load_td", use_container_width=True,
                    on_click=nap_du_lieu_mau
                )
        else:
            ds_sx = sorted(ds_gop, key=lambda s: s["ngay_dao_han"])
            sap_dh = [s for s in ds_sx if xac_dinh_trang_thai_so(s["ngay_dao_han"])[0] == "Sắp đáo hạn"]
            da_dh = [s for s in ds_sx if xac_dinh_trang_thai_so(s["ngay_dao_han"])[0] == "Đã đáo hạn"]

            the_chi_so([
                ("Sổ đang hoạt động", str(len(ds_sx) - len(da_dh))),
                ("Sắp đáo hạn", str(len(sap_dh))),
                ("Đã đáo hạn", str(len(da_dh))),
                ("Nhận khi đáo hạn", dinh_dang_tien(sum(s["tien_dao_han"] for s in ds_sx))),
            ])

            bo_loc = st.selectbox(
                T("Lọc theo trạng thái"),
                ["Tất cả", "Sắp đáo hạn", "Đang hoạt động", "Đã đáo hạn"],
                format_func=T, key="dh_bo_loc"
            )

            bang_dh = []
            dong_tien_thang = {}
            if tab_dh.open:
                for s in ds_sx:
                    tt, con_lai = xac_dinh_trang_thai_so(s["ngay_dao_han"])
                    if bo_loc != "Tất cả" and tt != bo_loc:
                        continue
                    thang_key = s["ngay_dao_han"].strftime("%Y-%m")
                    dong_tien_thang[thang_key] = dong_tien_thang.get(thang_key, 0.0) + s["tien_dao_han"]
                    bang_dh.append({
                        "Loại sản phẩm": s["loai"],
                        "Tên sổ tiết kiệm": T(s["ten_so"]),
                        "Ngày đáo hạn": s["ngay_dao_han"].strftime("%d/%m/%Y"),
                        "Số ngày còn lại": T(f"{max(con_lai, 0)} ngày"),
                        "Tiền gốc": dinh_dang_tien(s["tien_goc"]),
                        "Tiền lãi dự kiến": dinh_dang_tien(s["tong_lai"]),
                        "Tổng số tiền nhận được": dinh_dang_tien(s["tien_dao_han"]),
                        "Trạng thái": tt,
                    })

            if tab_dh.open:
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
                            x=cot_x, y=cot_y, color=MAU_BIEU_DO, height=240
                        )
                else:
                    st.info(T("Không có sổ nào phù hợp bộ lọc."))

        if ds_kkh:
            st.subheader(T("Ví tiết kiệm không kỳ hạn"))
            for vi in ds_kkh:
                kq_vi = vi.get("ket_qua") or {}
                with st.container(border=True):
                    c_info, c_action = st.columns([3, 1])
                    with c_info:
                        st.markdown(f"**{T(vi.get('ten_so', 'Ví không kỳ hạn'))}**")
                        st.caption(
                            f"{T('Số dư hiện tại')}: {dinh_dang_tien(kq_vi.get('so_du', 0))} · "
                            f"{T('Tiền lãi tích lũy')}: +{dinh_dang_tien(kq_vi.get('tong_lai', 0))}"
                        )
                    with c_action:
                        st.button(T("Quản lý ví"), key=f"td_mo_kkh_{vi['id']}",
                                  on_click=mo_vi_kkh, args=(vi["id"],), use_container_width=True)
            st.button(T("+ Tạo ví không kỳ hạn mới"), type="primary", key="td_tao_kkh_moi",
                      on_click=bat_dau_tao_vi_kkh, use_container_width=True)

    # ---- TAB 2: DANH SÁCH SỔ TIẾT KIỆM (CHỈNH SỬA, XÓA CÓ XÁC NHẬN, RÚT TRƯỚC HẠN) ----
    with tab_ds:
        if not ds_so and not ds_tl and not ds_kkh:
            st.info(T("Chưa có sổ tiết kiệm nào được lưu."))
        else:
            ds_quan_ly = list(ds_so) + list(ds_tl)
            so_sap_dao_han = sum(
                1 for s in ds_quan_ly
                if xac_dinh_trang_thai_so(s["ngay_dao_han"])[0] == "Sắp đáo hạn"
            )
            so_da_dao_han = sum(
                1 for s in ds_quan_ly
                if xac_dinh_trang_thai_so(s["ngay_dao_han"])[0] == "Đã đáo hạn"
            )
            the_chi_so([
                ("Sổ đang hoạt động", str(len(ds_quan_ly) - so_da_dao_han + len(ds_kkh))),
                ("Sắp đáo hạn", str(so_sap_dao_han)),
                ("Đã đáo hạn", str(so_da_dao_han)),
            ])
            if ds_kkh:
                st.subheader(T("Ví tiết kiệm không kỳ hạn"))
                for vi in ds_kkh:
                    kq_vi = vi.get("ket_qua") or {}
                    with st.container(border=True):
                        c_info, c_action = st.columns([3, 1])
                        with c_info:
                            st.markdown(f"**{T(vi.get('ten_so', 'Ví không kỳ hạn'))}**")
                            st.caption(
                                f"{T('Số dư hiện tại')}: {dinh_dang_tien(kq_vi.get('so_du', 0))} · "
                                f"{T('Tiền lãi tích lũy')}: +{dinh_dang_tien(kq_vi.get('tong_lai', 0))}"
                            )
                        with c_action:
                            st.button(T("Quản lý ví"), key=f"td_ds_mo_kkh_{vi['id']}",
                                      on_click=mo_vi_kkh, args=(vi["id"],), use_container_width=True)
                st.button(T("+ Tạo ví không kỳ hạn mới"), type="primary", key="td_ds_tao_kkh_moi",
                          on_click=bat_dau_tao_vi_kkh, use_container_width=True)
            if ds_so:
                st.subheader(T("Quản lý sổ có kỳ hạn"))
                for i in range(0, len(ds_so), 2):
                    cols = st.columns(2, gap="medium")
                    for cot, s in zip(cols, ds_so[i:i + 2]):
                        with cot:
                            st.markdown(ve_the_so_co_ky_han(s), unsafe_allow_html=True)

                lua_chon_ckh = {
                    s["id"]: f"{T(s['ten_so'])} ({dinh_dang_tien(s['tien_goc'])} · {s['lai_suat']:.2f}%)"
                    for s in ds_so
                }
                id_ckh = st.selectbox(
                    T("Chọn sổ để xem chi tiết, chỉnh sửa hoặc rút trước hạn"),
                    list(lua_chon_ckh.keys()),
                    format_func=lambda i: lua_chon_ckh[i],
                    key="td_chon_ckh"
                )
                so_ht = next(s for s in ds_so if s["id"] == id_ckh)

                with st.expander(T("Chỉnh sửa sổ đang chọn"), expanded=False):
                    ds_cach = ["Nhận lãi cuối kỳ", "Nhận lãi hàng tháng", "Tái tục cả gốc và lãi"]
                    ds_ts = ["Hàng tháng", "Hàng quý", "6 tháng một lần", "Hàng năm"]
                    ds_ky = list(LAI_SUAT_MAU.keys())

                    e1, e2 = st.columns(2, gap="large")
                    with e1:
                        ten_sua = st.text_input(T("Tên sổ tiết kiệm"), value=T(so_ht["ten_so"]), key=f"sua_ckh_ten_{id_ckh}")
                        goc_sua = nhap_tien("Số tiền muốn gửi", so_ht["tien_goc"], f"sua_ckh_goc_{id_ckh}", chinh_xac=True)
                        ngay_sua = st.date_input(T("Ngày gửi tiền"), value=so_ht["ngay_bat_dau"], key=f"sua_ckh_ngay_{id_ckh}")
                    with e2:
                        idx_ky = ds_ky.index(so_ht["so_thang"]) if so_ht["so_thang"] in ds_ky else 5
                        ky_sua = st.selectbox(
                            T("Kỳ hạn gửi"), ds_ky, index=idx_ky,
                            format_func=lambda x: T(f"{x} tháng"), key=f"sua_ckh_ky_{id_ckh}"
                        )
                        ls_sua = st.number_input(
                            T("Lãi suất năm (%)"), min_value=0.0, max_value=100.0,
                            value=float(so_ht["lai_suat"]), step=0.1, key=f"sua_ckh_ls_{id_ckh}"
                        )
                        cach_sua = st.selectbox(
                            T("Hình thức nhận lãi"), ds_cach, index=ds_cach.index(so_ht["cach_tra_lai"]),
                            format_func=T, key=f"sua_ckh_cach_{id_ckh}"
                        )
                        ts_sua = st.selectbox(
                            T("Tần suất tái đầu tư"), ds_ts, index=ds_ts.index(so_ht["tan_suat"]),
                            format_func=T, disabled=(cach_sua != "Tái tục cả gốc và lãi"),
                            key=f"sua_ckh_ts_{id_ckh}"
                        )

                    bu1, bu2 = st.columns(2)
                    with bu1:
                        if st.button(T("Cập nhật sổ tiết kiệm"), type="primary", key="btn_upd_ckh", use_container_width=True):
                            if not ten_sua.strip():
                                st.error(T("Vui lòng nhập tên sổ tiết kiệm."))
                            elif goc_sua <= 0:
                                st.error(T("Số tiền gửi phải lớn hơn 0."))
                            else:
                                so_cap_nhat = tinh_co_ky_han(
                                    goc_sua, ls_sua, ngay_sua, ky_sua, cach_sua, ts_sua,
                                    ten_so=ten_sua.strip(), ma_so=id_ckh
                                )
                                st.session_state.danh_sach_so = [
                                    so_cap_nhat if s["id"] == id_ckh else s for s in ds_so
                                ]
                                xoa_o_nhap_theo_tien_to(f"sua_ckh_goc_{id_ckh}_")
                                st.session_state.thong_bao_demo = "Đã cập nhật sổ tiết kiệm!"
                                st.rerun()
                    with bu2:
                        if nut_xoa_co_xac_nhan(f"del_ckh_{id_ckh}", "Xóa sổ đang chọn"):
                            st.session_state.danh_sach_so = [s for s in ds_so if s["id"] != id_ckh]
                            st.session_state.thong_bao_demo = "Đã xóa sổ tiết kiệm."
                            st.rerun()

                with st.expander(T("Mô phỏng rút tiền trước hạn"), expanded=LA_NANG_CAO):
                    a, b = st.columns(2)
                    ngay_min = so_ht["ngay_bat_dau"]
                    ngay_max = max(ngay_min, so_ht["ngay_dao_han"] - timedelta(days=1))
                    ngay_rut_md = min(ngay_min + timedelta(days=30), ngay_max)
                    khoa_rut = f"{so_ht['id']}_{ngay_min}_{ngay_max}"
                    with a:
                        ngay_rut = st.date_input(
                            T("Ngày muốn rút tiền"), value=ngay_rut_md,
                            min_value=ngay_min, max_value=ngay_max, key=f"rut_ngay_{khoa_rut}"
                        )
                    with b:
                        lai_rut = st.number_input(
                            T("Lãi suất rút trước hạn (%/năm)"), min_value=0.0, max_value=100.0,
                            value=0.1, step=0.05, key=f"rut_ls_{khoa_rut}"
                        )
                    kq_rut = tinh_rut_truoc_han(so_ht, ngay_rut, lai_rut)
                    the_chi_so([
                        ("Số ngày đã gửi", T(f"{kq_rut['so_ngay']} ngày")),
                        ("Lãi suất ban đầu", f"{kq_rut['lai_suat_ban_dau']:.2f}%"),
                        ("Lãi rút trước hạn", dinh_dang_tien(kq_rut["lai_rut"])),
                        ("Tổng tiền nhận lại", dinh_dang_tien(kq_rut["tong_nhan"])),
                    ])
                    st.info(
                        f"**{T('Lãi bị giảm so với lãi gốc')}:** {dinh_dang_tien(kq_rut['lai_bi_giam'])}. "
                        f"{T('Giải thích rút trước hạn')}"
                    )
                    if so_ht["cach_tra_lai"] == "Nhận lãi hàng tháng":
                        st.warning(T("Lưu ý nhận lãi hàng tháng khi rút sớm"))

                if LA_NANG_CAO:
                    with st.expander(T("Lịch tính lãi chi tiết"), expanded=False):
                        if tab_ds.open:
                            bang_du_lieu(doi_bang(
                                so_ht["bang_lich"],
                                ["Số dư đầu kỳ", "Tiền lãi", "Lãi đã trả", "Số dư cuối kỳ"]
                            ))

            if ds_tl:
                st.divider()
                st.subheader(T("Quản lý sổ tích lũy"))
                for i in range(0, len(ds_tl), 2):
                    cols = st.columns(2, gap="medium")
                    for cot, s in zip(cols, ds_tl[i:i + 2]):
                        with cot:
                            st.markdown(ve_the_so_tich_luy(s), unsafe_allow_html=True)

                map_tl = {s["id"]: f"{T(s['ten_so'])} ({dinh_dang_tien(s['gop_hang_thang'])}/{T('Tháng').lower()})" for s in ds_tl}
                id_tl = st.selectbox(
                    T("Chọn sổ tích lũy để xem hoặc chỉnh sửa"),
                    list(map_tl.keys()), format_func=lambda i: map_tl[i], key="td_chon_tl"
                )
                tl_ht = next(s for s in ds_tl if s["id"] == id_tl)

                with st.expander(T("Chỉnh sửa sổ đang chọn"), expanded=False):
                    ds_ky_tl = [3, 6, 9, 12, 18, 24, 36, 48, 60]
                    ds_td = ["Góp đầu tháng", "Góp cuối tháng"]
                    e1, e2 = st.columns(2, gap="large")
                    with e1:
                        ten_tl_s = st.text_input(T("Tên sổ tích lũy"), value=T(tl_ht["ten_so"]), key=f"sua_tl_ten_{id_tl}")
                        vd_s = nhap_tien("Số tiền góp ban đầu", tl_ht["von_ban_dau"], f"sua_tl_vd_{id_tl}", cho_phep_0=True, chinh_xac=True)
                        gop_s = nhap_tien("Số tiền góp định kỳ mỗi tháng", tl_ht["gop_hang_thang"], f"sua_tl_gop_{id_tl}", cho_phep_0=True, chinh_xac=True)
                    with e2:
                        ngay_s = st.date_input(T("Ngày bắt đầu"), value=tl_ht["ngay_bat_dau"], key=f"sua_tl_ngay_{id_tl}")
                        idx_k = ds_ky_tl.index(tl_ht["so_thang"]) if tl_ht["so_thang"] in ds_ky_tl else 3
                        ky_s = st.selectbox(
                            T("Thời gian tiết kiệm"), ds_ky_tl, index=idx_k,
                            format_func=lambda x: T(f"{x} tháng"), key=f"sua_tl_ky_{id_tl}"
                        )
                        ls_s = st.number_input(
                            T("Lãi suất năm (%)"), min_value=0.0, max_value=100.0,
                            value=float(tl_ht["lai_suat"]), step=0.1, key=f"sua_tl_ls_{id_tl}"
                        )
                        td_s = st.selectbox(
                            T("Thời điểm góp tiền"), ds_td, index=ds_td.index(tl_ht["thoi_diem_gop"]),
                            format_func=T, key=f"sua_tl_td_{id_tl}"
                        )

                    bu1, bu2 = st.columns(2)
                    with bu1:
                        if st.button(T("Cập nhật sổ tích lũy"), type="primary", key="btn_upd_tl", use_container_width=True):
                            if not ten_tl_s.strip():
                                st.error(T("Vui lòng nhập tên sổ tiết kiệm."))
                            elif vd_s <= 0 and gop_s <= 0:
                                st.error(T("Số tiền khởi điểm hoặc khoản góp hàng tháng phải lớn hơn 0."))
                            else:
                                tl_moi = tinh_tich_luy(
                                    vd_s, gop_s, ls_s, ngay_s, ky_s,
                                    thoi_diem_gop=td_s, ten_so=ten_tl_s.strip(), ma_so=id_tl
                                )
                                st.session_state.danh_sach_tich_luy = [
                                    tl_moi if s["id"] == id_tl else s for s in ds_tl
                                ]
                                xoa_o_nhap_theo_tien_to(f"sua_tl_vd_{id_tl}_")
                                xoa_o_nhap_theo_tien_to(f"sua_tl_gop_{id_tl}_")
                                st.session_state.thong_bao_demo = "Đã cập nhật sổ tích lũy!"
                                st.rerun()
                    with bu2:
                        if nut_xoa_co_xac_nhan(f"del_tl_{id_tl}", "Xóa sổ đang chọn"):
                            st.session_state.danh_sach_tich_luy = [s for s in ds_tl if s["id"] != id_tl]
                            st.session_state.thong_bao_demo = "Đã xóa sổ tiết kiệm."
                            st.rerun()

                if LA_NANG_CAO:
                    with st.expander(T("Lịch gửi góp chi tiết"), expanded=False):
                        if tab_ds.open:
                            bang_du_lieu(doi_bang(
                                tl_ht["bang_lich"],
                                ["Số dư đầu kỳ", "Tiền góp", "Tiền lãi", "Số dư cuối kỳ"]
                            ))

    # ---- TAB 3: LỊCH SỬ GIAO DỊCH (CHỈNH SỬA / XÓA CÓ XÁC NHẬN + CSV) ----
    with tab_gd:
        if st.session_state.giao_dich:
            tong_gui = sum(g["so_tien"] for g in st.session_state.giao_dich if g["loai"] == "Gửi tiền")
            tong_rut = sum(g["so_tien"] for g in st.session_state.giao_dich if g["loai"] == "Rút tiền")
            the_chi_so([
                ("Tổng tiền đã gửi", dinh_dang_tien(tong_gui)),
                ("Tổng tiền đã rút", dinh_dang_tien(tong_rut)),
                ("Số dư thuần từ giao dịch", dinh_dang_tien(tong_gui - tong_rut)),
            ])
        if tab_gd.open:
            if kkh and kkh["lich_gd_chi_tiet"]:
                ds_gd_bang = doi_bang([{
                    "Ngày": gd["ngay"].strftime("%d/%m/%Y"),
                    "Loại giao dịch": ("+ " if gd["loai"] == "Gửi tiền" else "− ") + T(gd["loai"]),
                    "Số tiền": gd["so_tien"],
                    "Số dư sau giao dịch": gd["so_du_sau"],
                } for gd in sorted(kkh["lich_gd_chi_tiet"], key=lambda x: x["ngay"], reverse=True)],
                    ["Số tiền", "Số dư sau giao dịch"]
                )
                bang_du_lieu(ds_gd_bang)
                tai_csv(T("Tải lịch sử giao dịch (CSV)"), ds_gd_bang, f"savora_giao_dich_{MA_TIEN}.csv")
            elif st.session_state.giao_dich:
                ds_gd_bang = doi_bang([{
                    "Ngày": gd["ngay"].strftime("%d/%m/%Y"),
                    "Loại giao dịch": ("+ " if gd["loai"] == "Gửi tiền" else "− ") + T(gd["loai"]),
                    "Số tiền": gd["so_tien"],
                } for gd in sorted(st.session_state.giao_dich, key=lambda x: x["ngay"], reverse=True)], ["Số tiền"])
                bang_du_lieu(ds_gd_bang)
                tai_csv(T("Tải lịch sử giao dịch (CSV)"), ds_gd_bang, f"savora_giao_dich_{MA_TIEN}.csv")
            else:
                st.markdown(
                    f'<div class="empty-box">'
                    f'<div class="empty-icon">{icon("file-text", 26)}</div>'
                    f'<div class="empty-title">{T("Chưa có giao dịch nào.")}</div>'
                    f'</div>',
                    unsafe_allow_html=True
                )

        if st.session_state.giao_dich:
            ts = st.session_state.kkh_tham_so
            ngay_gui_kkh = ts["ngay_bat_dau"]
            ngay_kt_kkh = them_thang(ngay_gui_kkh, int(ts["so_thang"]))
            with st.expander(T("Chỉnh sửa hoặc xóa từng giao dịch"), expanded=False):
                ds_gd_sx = sorted(st.session_state.giao_dich, key=lambda x: x["ngay"])
                nhan_gd = {
                    gd["id"]: f"{gd['ngay'].strftime('%d/%m/%Y')} · {T(gd['loai'])} · {dinh_dang_tien(gd['so_tien'])}"
                    for gd in ds_gd_sx
                }
                id_gd_chon = st.selectbox(
                    T("Chọn giao dịch"), list(nhan_gd.keys()),
                    format_func=lambda i: nhan_gd[i], key="td_chon_gd"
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
                    if st.button(T("Lưu thay đổi"), type="primary", key="btn_save_gd_td", use_container_width=True):
                        so_moi = phan_tich_so(tien_sua_str)
                        so_vnd_moi = round(so_moi, NGOAI_TE[MA_TIEN]["le"]) * TY_GIA if so_moi else 0.0
                        if not ngay_gui_kkh <= ngay_sua < ngay_kt_kkh:
                            st.error(T("Ngày giao dịch nằm ngoài thời gian mô phỏng."))
                        elif so_vnd_moi <= 0:
                            st.error(T("Số tiền giao dịch phải lớn hơn 0."))
                        else:
                            gd_moi = {**gd_ht, "ngay": ngay_sua, "loai": loai_sua, "so_tien": so_vnd_moi}
                            ds_moi = [gd_moi if g["id"] == id_gd_chon else g for g in st.session_state.giao_dich]
                            loi_gd = kiem_tra_giao_dich(ds_moi)
                            if loi_gd:
                                st.error(loi_gd)
                            else:
                                st.session_state.giao_dich = ds_moi
                                dong_bo_kkh()
                                st.session_state.thong_bao_demo = "Đã cập nhật giao dịch."
                                st.rerun()
                with b_xoa:
                    if nut_xoa_co_xac_nhan(f"del_gd_{id_gd_chon}", "Xóa giao dịch này"):
                        ds_moi = [g for g in st.session_state.giao_dich if g["id"] != id_gd_chon]
                        loi_gd = kiem_tra_giao_dich(ds_moi)
                        if loi_gd:
                            st.error(loi_gd)
                        else:
                            st.session_state.giao_dich = ds_moi
                            dong_bo_kkh()
                            st.rerun()

                st.divider()
                if nut_xoa_co_xac_nhan("del_all_gd", "Xóa toàn bộ giao dịch"):
                    st.session_state.giao_dich = []
                    dong_bo_kkh()
                    st.rerun()


# ============================================================
# E. PHÂN TÍCH (5 TABS GỌN: SO SÁNH, LÃI KÉP, LẠM PHÁT, BÁO CÁO, NGOẠI TỆ)
# ============================================================

elif trang == "Phân tích":

    st.markdown(
        f'<div class="page-header"><div>'
        f'<div class="page-title">{T("Phân tích")}</div>'
        f'<div class="page-sub">{T("So sánh phương án, tìm hiểu lãi kép và sức mua, rồi xem báo cáo danh mục.")}</div>'
        f'</div></div>',
        unsafe_allow_html=True
    )

    tab_sp, tab_lk, tab_lp, tab_bc, tab_nt = st.tabs([
        T("So sánh sản phẩm"),
        T("Tính lãi kép"),
        T("Lạm phát & Sức mua"),
        T("Báo cáo tài chính"),
        T("Quy đổi ngoại tệ"),
    ], on_change="rerun", key="phan_tich_tabs")

    # ---- TAB 1: SO SÁNH SẢN PHẨM ----
    with tab_sp:
        with st.container(border=True):
            st.subheader(T("Thiết lập"))
            st.caption(T("Chỉnh các thông số bên dưới để xem kết quả mô phỏng."))
            a, b = st.columns(2, gap="large")
            with a:
                tien_goc = nhap_tien(
                    "Số tiền đầu tư", 100_000_000, "ss_goc",
                    muc_nhanh=[50_000_000, 100_000_000, 200_000_000, 500_000_000]
                )
                so_thang = st.selectbox(
                    T("Thời gian gửi"), [3, 6, 9, 12, 18, 24, 36],
                    index=3, format_func=lambda x: T(f"{x} tháng"), key="ss_ky"
                )
            with b:
                lai_ckh = st.number_input(T("Lãi suất có kỳ hạn (%/năm)"), min_value=0.0, max_value=100.0, value=5.5, step=0.1, key="ss_l_ckh")
                lai_kkh = st.number_input(T("Lãi suất không kỳ hạn (%/năm)"), min_value=0.0, max_value=100.0, value=0.5, step=0.1, key="ss_l_kkh")

        if st.button(T("So sánh hai sản phẩm"), type="primary", key="btn_cmp_prod"):
            if tien_goc <= 0:
                st.error(T("Số tiền gửi phải lớn hơn 0."))
            else:
                st.session_state.ket_qua_so_sanh = {
                    "goc": tien_goc,
                    "ckh": tinh_co_ky_han(tien_goc, lai_ckh, date.today(), so_thang, "Nhận lãi cuối kỳ", "Hàng tháng"),
                    "kkh": tinh_khong_ky_han(tien_goc, lai_kkh, date.today(), so_thang, [], [])
                }

        ss = st.session_state.ket_qua_so_sanh
        if ss and tab_sp.open:
            chenh = ss["ckh"]["tong_nhan"] - ss["kkh"]["so_du"]
            with st.container(border=True):
                st.subheader(T("Kết quả mô phỏng"))
                if chenh > 0:
                    st.success(f"{T('Gửi có kỳ hạn cao hơn')} **{dinh_dang_tien(chenh)}**.")
                elif chenh < 0:
                    st.info(f"{T('Gửi không kỳ hạn cao hơn')} **{dinh_dang_tien(-chenh)}**.")
                else:
                    st.info(T("Hai phương án có giá trị tương đương."))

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
                    height=260
                )

    # ---- TAB 2: TÍNH LÃI KÉP ----
    with tab_lk:
        with st.container(border=True):
            st.subheader(T("Thiết lập"))
            st.caption(T("Chỉnh các thông số bên dưới để xem kết quả mô phỏng."))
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

        if tab_lk.open:
            lai_don = goc * (lai_nam / 100.0) * so_nam
            lai_kep = goc * (1.0 + (lai_nam / 100.0) / tan_suat) ** (tan_suat * so_nam) - goc
            with st.container(border=True):
                st.subheader(T("Kết quả mô phỏng"))
                the_chi_so([
                    ("Tiền lãi đơn", dinh_dang_tien(lai_don)),
                    ("Tiền lãi kép", dinh_dang_tien(lai_kep)),
                    ("Chênh lệch", f"+{dinh_dang_tien(lai_kep - lai_don)}"),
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
                        {cot_x: moc_nam, T("Lãi đơn"): ds_don, T("Lãi kép"): ds_kep},
                        x=cot_x, y=[T("Lãi đơn"), T("Lãi kép")],
                        color=[MAU_BIEU_DO_PHU, MAU_BIEU_DO], height=265
                    )

    # ---- TAB 3: LẠM PHÁT & SỨC MUA ----
    with tab_lp:
        with st.container(border=True):
            st.subheader(T("Thiết lập"))
            st.caption(T("Chỉnh các thông số bên dưới để xem kết quả mô phỏng."))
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

        if tab_lp.open and goc_lp > 0:
            kq_lp = tinh_lam_phat(goc_lp, ls_dn, ty_le_lp, so_nam_lp, ts_lp)
            la_duong = kq_lp["lai_suat_thuc"] >= 0
            st.markdown(
                badge_trang_thai("Lãi suất thực dương" if la_duong else "Lãi suất thực âm"),
                unsafe_allow_html=True
            )
            st.write("")
            with st.container(border=True):
                st.subheader(T("Kết quả mô phỏng"))
                the_chi_so([
                    ("Lãi suất thực (Fisher)", f"{kq_lp['lai_suat_thuc']:+.2f}%"),
                    ("Giá trị danh nghĩa", dinh_dang_tien(kq_lp["gia_tri_danh_nghia"])),
                    ("Sức mua thực tế (quy đổi hiện tại)", dinh_dang_tien(kq_lp["suc_mua_thuc"])),
                    ("Giá trị bị lạm phát bào mòn", dinh_dang_tien(kq_lp["hao_hut_lam_phat"])),
                ])
            if la_duong:
                st.success(f"**{T('Lãi thực nhận sau lạm phát')}:** +{dinh_dang_tien(kq_lp['lai_thuc'])}. {T('Giải thích lãi suất thực dương')}")
            else:
                st.warning(f"**{T('Lãi thực nhận sau lạm phát')}:** −{dinh_dang_tien(abs(kq_lp['lai_thuc']))}. {T('Cảnh báo lãi suất thực âm')}")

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
                    height=265
                )

    # ---- TAB 4: BÁO CÁO TÀI CHÍNH (3 CHỈ SỐ ĐẦU TRANG + KHU VỰC THU GỌN) ----
    with tab_bc:
        if tab_bc.open:
            ds_so = st.session_state.danh_sach_so
            ds_tl = st.session_state.danh_sach_tich_luy
            ds_kkh = lay_danh_sach_vi_kkh()
            kkh = tong_hop_ket_qua_kkh(ds_kkh)
            ds_mt = st.session_state.danh_sach_muc_tieu
            th = tong_hop_danh_muc(ds_so, kkh, ds_mt, ds_tl)

            if any(vi.get("can_tinh_lai", False) for vi in ds_kkh):
                st.warning(
                    f"**{T('Tiết kiệm không kỳ hạn')}:** "
                    f"{T('Thông số đã thay đổi. Vui lòng tính toán lại để cập nhật kết quả.')}"
                )

            # Ba chỉ số cốt lõi đặt trong một vùng riêng để dễ quét mắt
            with st.container(border=True):
                st.subheader(T("Tổng quan danh mục"))
                the_chi_so([
                    ("Tổng tài sản tiết kiệm", dinh_dang_tien(th["tong_gia_tri_tiet_kiem"])),
                    ("Tổng vốn đã góp", dinh_dang_tien(th["tong_goc"])),
                    ("Tổng tiền lãi", dinh_dang_tien(th["tong_lai"])),
                ])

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
            for vi in ds_kkh:
                kq_vi = vi.get("ket_qua")
                if not kq_vi or vi.get("can_tinh_lai", False):
                    continue
                bao_cao.append({
                    "Sản phẩm": f"{T('Tiết kiệm không kỳ hạn')} — {T(vi.get('ten_so', 'Ví không kỳ hạn'))}",
                    "Tiền gốc": kq_vi["von_goc_rong"],
                    "Tiền lãi": kq_vi["tong_lai"],
                    "Số dư còn trong sổ": kq_vi["so_du"],
                    "Lãi đã nhận định kỳ": 0.0,
                    "Tổng giá trị": kq_vi["so_du"],
                    "Ngày bắt đầu": kq_vi["ngay_bat_dau"].isoformat(),
                    "Ngày kết thúc": (kq_vi["ngay_ket_thuc"] - timedelta(days=1)).isoformat(),
                    "Trạng thái": "Đang hoạt động",
                })

            if not bao_cao:
                st.info(T("Chưa có kết quả mô phỏng để tạo báo cáo."))
            else:
                with st.expander(T("Biểu đồ phân tích tài sản"), expanded=True):
                    c_b1, c_b2 = st.columns(2, gap="medium")
                    with c_b1:
                        st.markdown(f'<div class="chart-title">{T("So sánh các hình thức tiết kiệm")} ({MA_TIEN})</div>', unsafe_allow_html=True)
                        st.bar_chart(
                            {
                                T("Sản phẩm"): [T("Tiết kiệm có kỳ hạn"), T("Tiết kiệm tích lũy"), T("Tiết kiệm không kỳ hạn")],
                                T("Tiền gốc"): [quy_doi(th["goc_ckh"]), quy_doi(th["goc_tl"]), quy_doi(th["goc_kkh"])],
                                T("Tiền lãi"): [quy_doi(th["lai_ckh"]), quy_doi(th["lai_tl"]), quy_doi(th["lai_kkh"])],
                            },
                            x=T("Sản phẩm"), y=[T("Tiền gốc"), T("Tiền lãi")],
                            color=[MAU_BIEU_DO, MAU_BIEU_DO_PHU], height=240
                        )
                    with c_b2:
                        st.markdown(f'<div class="chart-title">{T("Biểu đồ tổng quan tài sản theo thời gian")} ({MA_TIEN})</div>', unsafe_allow_html=True)
                        moc_ngay, gia_tri_moc = tong_hop_dong_thoi_gian(ds_so, kkh, ds_tl)
                        cot_x = T("Mốc thời gian")
                        cot_y = f"{T('Số dư dự kiến')} ({MA_TIEN})"
                        st.area_chart({cot_x: moc_ngay, cot_y: gia_tri_moc}, x=cot_x, y=cot_y, color=MAU_BIEU_DO, height=240)

                with st.expander(T("Bảng chi tiết theo sổ & Xuất CSV"), expanded=LA_NANG_CAO):
                    bang = doi_bang(bao_cao, [
                        "Tiền gốc", "Tiền lãi", "Số dư còn trong sổ", "Lãi đã nhận định kỳ", "Tổng giá trị"
                    ])
                    bang_du_lieu(bang)
                    tai_csv(T("Tải báo cáo tổng hợp (CSV)"), bang, f"savora_bao_cao_{MA_TIEN}.csv")

            with st.expander(T("Lịch sử giao dịch"), expanded=False):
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

            with st.expander(T("Lịch sử thay đổi lãi suất"), expanded=False):
                if st.session_state.thay_doi_lai_suat:
                    ds_lai = [{
                        "Ngày hiệu lực": x["ngay"].strftime("%d/%m/%Y"),
                        "Lãi suất mới": f"{x['lai_suat']:.2f}%"
                    } for x in sorted(st.session_state.thay_doi_lai_suat, key=lambda x: x["ngay"])]
                    bang_du_lieu(ds_lai)
                    tai_csv(T("Tải lịch sử lãi suất (CSV)"), ds_lai, "savora_lai_suat.csv")
                else:
                    st.caption(T("Chưa có thay đổi lãi suất."))

    # ---- TAB 5: QUY ĐỔI NGOẠI TỆ ----
    with tab_nt:
        st.warning(T("Công cụ quy đổi ngoại tệ mô phỏng"))
        bang_ty_gia = st.session_state.ty_gia

        with st.container(border=True):
            st.subheader(T("Thiết lập"))
            a, b, c = st.columns(3)
            with a:
                chuoi = st.text_input(T("Số tiền"), value="100", key="nt_so_tien")
            with b:
                tu = st.selectbox(T("Từ"), list(NGOAI_TE), index=1, format_func=lambda m: f"{m} - {T(NGOAI_TE[m]['ten'])}", key="nt_tu")
            with c:
                sang = st.selectbox(T("Sang"), list(NGOAI_TE), index=0, format_func=lambda m: f"{m} - {T(NGOAI_TE[m]['ten'])}", key="nt_sang")

        so = phan_tich_so(chuoi)
        if so is None or so < 0:
            st.error(T("Vui lòng nhập số tiền hợp lệ lớn hơn 0 (chỉ dùng chữ số và dấu . hoặc ,)."))
        else:
            ty_gia_cap = bang_ty_gia[tu] / bang_ty_gia[sang]
            ket_qua = so * ty_gia_cap
            with st.container(border=True):
                st.subheader(T("Kết quả mô phỏng"))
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

        with st.expander(T("Bảng tỷ giá đang dùng"), expanded=LA_NANG_CAO):
            bang_du_lieu([{
                "Mã": m,
                "Tên": T(NGOAI_TE[m]["ten"]),
                "VND cho 1 đơn vị": viet_so(bang_ty_gia[m], 2)
            } for m in NGOAI_TE if m != "VND"])


# ============================================================
# CHÂN TRANG
# ============================================================

st.divider()
st.caption(f"{T('Chân trang')}")
