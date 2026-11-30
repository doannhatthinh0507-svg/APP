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
# 1. GIAO DIỆN HIỆN ĐẠI (Be Vietnam Pro, bo góc 14-16px, ít màu)
#    Nền: #F4F7FA | Card: #FFFFFF | Chữ: #0F172A | Phụ: #64748B
#    Nhấn chính: #15803D (Xanh lá) | Nhấn phụ nhẹ: #ECFDF5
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
    width: 260px !important;
    min-width: 260px !important;
    max-width: 260px !important;
}
section[data-testid="stSidebar"] > div {
    padding-top: 1.2rem;
    padding-left: 1rem;
    padding-right: 1rem;
}

/* Brand Sidebar */
.sidebar-brand {
    display: flex;
    align-items: center;
    gap: 10px;
    margin-bottom: 4px;
}
.sidebar-brand-title {
    font-size: 20px;
    font-weight: 800;
    color: #0F172A;
    letter-spacing: -0.3px;
}
.sidebar-brand-sub {
    font-size: 12px;
    color: #64748B;
    margin-bottom: 16px;
}

/* Tiêu đề & chữ */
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

/* Card & Form mặc định của Streamlit */
[data-testid="stMetric"],
[data-testid="stForm"],
[data-testid="stExpander"] {
    background: #FFFFFF;
    border: 1px solid #E2E8F0;
    border-radius: 14px;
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

/* Nút bấm chuẩn */
.stButton button, .stDownloadButton button, .stFormSubmitButton button {
    background: #FFFFFF;
    border: 1px solid #CBD5E1;
    border-radius: 12px;
    transition: all 0.18s ease;
    box-shadow: 0 1px 3px rgba(15, 23, 42, 0.03);
}
.stButton button:hover, .stDownloadButton button:hover {
    border-color: #15803D;
    background: #F8FAFC;
    transform: translateY(-1px);
}
.stButton button p, .stDownloadButton button p, .stFormSubmitButton button p {
    color: #0F172A !important;
    font-weight: 600;
    font-size: 14px;
}
.stButton button[kind="primary"], .stFormSubmitButton button[kind="primary"] {
    background: #15803D;
    border-color: #15803D;
}
.stButton button[kind="primary"]:hover {
    background: #166534;
    border-color: #166534;
}
.stButton button[kind="primary"] p {
    color: #FFFFFF !important;
}

/* Thẻ số dư Hero (giống hình mẫu với hiệu ứng sóng/cột nhẹ) */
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

/* Nút lối tắt Chức năng ưa thích (bo góc 14px, căn trái gọn gàng) */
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

/* Thẻ Tổng quan tài chính (3 card ngang có icon + đường sóng) */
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
    font-size:
