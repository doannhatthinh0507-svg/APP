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
# 1. GIAO DIỆN HIỆN ĐẠI (Be Vietnam Pro, Sidebar Navigation 1 dòng)
#    Nền: #F4F7FA | Card: #FFFFFF | Chữ: #0F172A | Phụ: #64748B
#    Nhấn chính: #15803D (Xanh lá) | Nền chọn: #DCFCE7
# ============================================================

st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Be+Vietnam+Pro:wght@400;500;600;700;800&display=swap');

html, body, [class*="css"], .stApp, button, input, select, textarea {
    font-family: 'Be Vietnam Pro', -apple-system, BlinkMacSystemFont, "Segoe UI", sans-serif !important;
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
.sidebar-brand-sub {
    font-size: 12px;
    color: #64748B;
    margin-bottom: 16px;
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

/* Mục ĐANG ĐƯỢC CHỌN (Nền xanh nhạt, chữ & icon xanh đậm) */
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

/* Card, Form & Container có viền ở nội dung chính (hỗ trợ cả Streamlit cũ & mới) */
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
    "ngon_ngu": "vi",
    "hien_so_du": False,
    "thong_bao_demo": None,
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
# ĐA NGÔN NGỮ: 7 NGÔN NGỮ PHỔ BIẾN
# Thứ tự tuple: (en, zh, ja, ko, fr, es)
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
    # Menu, Sidebar & Demo
    'Tổng quan': ('Overview', '总览', '概要', '개요', 'Aperçu', 'Resumen'),
    'Tiết kiệm có kỳ hạn': ('Term deposit', '定期存款', '定期預金', '정기예금', 'Dépôt à terme', 'Plazo fijo'),
    'Tiết kiệm không kỳ hạn': ('Demand deposit', '活期存款', '普通預金', '자유입출금', 'Dépôt à vue', 'A la vista'),
    'So sánh tiết kiệm': ('Compare savings', '储蓄对比', '預金比較', '예금 비교', 'Comparer', 'Comparar ahorro'),
    'Mục tiêu tiết kiệm': ('Savings goal', '储蓄目标', '貯蓄目標', '저축 목표', 'Objectif épargne', 'Meta de ahorro'),
    'Quy đổi ngoại tệ': ('Currency converter', '货币换算', '通貨換算', '환율 계산', 'Devises', 'Conversor divisas'),
    'Báo cáo tài chính': ('Financial report', '财务报表', '財務レポート', '재무 보고서', 'Rapport financier', 'Informe financiero'),
    'Danh mục': ('Categories', '菜单目录', 'メニュー', '카테고리', 'Catégories', 'Categorías'),
    'Chế độ demo': ('Demo mode', '演示模式', 'デモモード', '데모 모드', 'Mode démo', 'Modo demo'),
    'Nạp dữ liệu mẫu': ('Load sample data', '加载示例数据', 'サンプルを読込', '샘플 데이터 로드', 'Charger exemples', 'Cargar datos demo'),
    'Đặt lại dữ liệu': ('Reset data', '重置数据', 'データをリセット', '데이터 초기화', 'Réinitialiser', 'Restablecer datos'),
    'Đã nạp dữ liệu mẫu thành công!': ('Sample data loaded!', '示例数据加载成功！', 'サンプルデータを読み込みました！', '샘플 데이터를 불러왔습니다!', 'Données d’exemple chargées !', '¡Datos de muestra cargados!'),
    'Đã đặt lại toàn bộ dữ liệu.': ('All data has been reset.', '已重置所有数据。', 'すべてのデータをリセットしました。', '모든 데이터가 초기화되었습니다.', 'Toutes les données ont été réinitialisées.', 'Todos los datos se han restablecido.'),
    'Loại tiền tệ': ('Currency', '货币单位', '通貨', '통화', 'Devise', 'Moneda'),
    'Nền tảng quản lý tài chính cá nhân': ('Personal finance platform', '个人理财管理平台', '個人資産管理プラットフォーム', '개인 재무 관리 플랫폼', 'Gestion financière personnelle', 'Gestión financiera personal'),
    'Tỷ giá mẫu, không cập nhật tự động.': ('Sample rate, not updated automatically.', '参考汇率，不会自动更新。', '参考レートであり、自動更新されません。', '샘플 환율이며 자동 업데이트되지 않습니다.', 'Taux indicatif, non mis à jour automatiquement.', 'Tasa de muestra, no se actualiza automáticamente.'),
    'Phiên bản SAVORA 4.3': ('SAVORA version 4.3', 'SAVORA 4.3 版本', 'SAVORA バージョン 4.3', 'SAVORA 버전 4.3', 'Version SAVORA 4.3', 'Versión SAVORA 4.3'),
    'tháng': ('months', '个月', 'か月', '개월', 'mois', 'meses'),

    # Tổng quan & Biểu đồ
    'Chào mừng trở lại,': ('Welcome back,', '欢迎回来，', 'おかえりなさい、', '다시 오신 것을 환영합니다,', 'Bon retour,', 'Bienvenido de nuevo,'),
    'Tài khoản mô phỏng SAVORA': ('SAVORA demo account', 'SAVORA 模拟账户', 'SAVORA デモ口座', 'SAVORA 모의 계좌', 'Compte démo SAVORA', 'Cuenta demo SAVORA'),
    'Hiện số dư': ('Show balance', '显示余额', '残高を表示', '잔액 표시', 'Afficher le solde', 'Mostrar saldo'),
    'Trạng thái: Đang hoạt động': ('Status: Active', '状态：正常运行', 'ステータス：アクティブ', '상태: 활성', 'Statut : Actif', 'Estado: Activo'),
    'Chức năng ưa thích': ('Favourite features', '常用功能', 'お気に入り機能', '즐겨찾기 기능', 'Fonctions favorites', 'Funciones favoritas'),
    'Tổng quan tài chính': ('Financial overview', '财务概览', '資産概要', '재무 요약', 'Aperçu financier', 'Resumen financiero'),
    'Tổng tiền tiết kiệm': ('Total savings', '储蓄总额', '総貯蓄額', '총 저축액', 'Épargne totale', 'Ahorro total'),
    'Tổng tiền lãi': ('Total interest', '总利息', '総利息', '총 이자', 'Intérêts totaux', 'Interés total'),
    'Số dư có kỳ hạn': ('Term deposit balance', '定期存款余额', '定期預金残高', '정기예금 잔액', 'Solde à terme', 'Saldo a plazo fijo'),
    'Số dư không kỳ hạn': ('Demand deposit balance', '活期存款余额', '普通預金残高', '자유입출금 잔액', 'Solde à vue', 'Saldo a la vista'),
    'Biểu đồ phân tích tài sản': ('Asset analytics', '资产分析图表', '資産分析チャート', '자산 분석 차트', 'Analyse des actifs', 'Análisis de activos'),
    'Cơ cấu Tiền gốc & Tiền lãi': ('Principal vs Interest', '本金与利息结构', '元本と利息の構成', '원금 및 이자 구성', 'Capital vs Intérêts', 'Capital e intereses'),
    'Hạng mục': ('Category', '类别', '項目', '항목', 'Catégorie', 'Categoría'),
    'Xu hướng tăng trưởng tài sản': ('Asset growth trend', '资产增长趋势', '資産推移トレンド', '자산 성장 추세', 'Croissance des actifs', 'Tendencia de crecimiento'),
    'Hãy mô phỏng ít nhất một khoản Tiết kiệm có kỳ hạn hoặc Không kỳ hạn để xem biểu đồ phân tích tài sản tại đây.': (
        'Simulate at least one Term or Demand deposit to view your asset analytics charts here.',
        '请至少模拟一笔定期或活期存款，以在此查看资产分析图表。',
        '定期預金または普通預金を1件以上シミュレーションすると、ここに分析グラフが表示されます。',
        '정기예금 또는 자유입출금을 하나 이상 시뮬레이션하면 여기에 자산 분석 차트가 표시됩니다.',
        'Simulez au moins un dépôt à terme ou à vue pour afficher les graphiques ici.',
        'Simula al menos un depósito a plazo o a la vista para ver los gráficos aquí.'
    ),
    'Lịch sử giao dịch gần đây': ('Recent transactions', '近期交易记录', '最近の取引履歴', '최근 거래 내역', 'Transactions récentes', 'Transacciones recientes'),
    'Bạn chưa có giao dịch nào.': ('You have no transactions yet.', '您暂无任何交易记录。', '取引履歴はまだありません。', '아직 거래 내역이 없습니다.', 'Vous n’avez aucune transaction.', 'Aún no tienes transacciones.'),
    '+ Tạo giao dịch mới': ('+ Create new transaction', '+ 新建交易', '+ 新規取引を作成', '+ 새 거래 추가', '+ Nouvelle transaction', '+ Crear transacción'),

    # Tiết kiệm có kỳ hạn
    'Lãi suất mẫu chỉ phục vụ mô phỏng, không cập nhật từ ngân hàng.': ('Sample rates are for simulation only and are not updated from any bank.', '参考利率仅用于模拟，不与银行实时同步。', '参考金利はシミュレーション用で、銀行と連動していません。', '샘플 금리는 시뮬레이션 전용이며 은행과 연동되지 않습니다.', 'Taux indicatifs pour simulation uniquement.', 'Tasas de muestra solo para simulación.'),
    'Thông tin khoản tiền gửi': ('Deposit details', '存款信息', '預金詳細', '예금 정보', 'Détails du dépôt', 'Detalles del depósito'),
    'Số tiền muốn gửi': ('Deposit amount', '存款金额', '預入金額', '예치 금액', 'Montant du dépôt', 'Monto a depositar'),
    'Ngày gửi tiền': ('Deposit date', '存款日期', '預入日', '예치일', 'Date du dépôt', 'Fecha de depósito'),
    'Kỳ hạn gửi': ('Term', '存款期限', '預入期間', '예치 기간', 'Durée', 'Plazo'),
    'Lãi suất năm (%)': ('Annual interest rate (%)', '年利率 (%)', '年利率 (%)', '연 이율 (%)', 'Taux annuel (%)', 'Tasa anual (%)'),
    'Hình thức nhận lãi': ('Interest payment', '付息方式', '利払方法', '이자 수령 방식', 'Versement des intérêts', 'Pago de intereses'),
    'Nhận lãi cuối kỳ': ('At maturity', '到期一次付息', '満期一括受取', '만기 일시 수령', 'À l’échéance', 'Al vencimiento'),
    'Nhận lãi hàng tháng': ('Monthly payout', '按月付息', '毎月受取', '매월 수령', 'Versement mensuel', 'Pago mensual'),
    'Tái tục cả gốc và lãi': ('Reinvest principal and interest', '本息自动转存', '元利自動継続', '원리금 재투자', 'Réinvestir capital et intérêts', 'Reinvertir capital e intereses'),
    'Tần suất tái đầu tư': ('Reinvestment frequency', '复利周期', '複利周期', '재투자 주기', 'Fréquence de capitalisation', 'Frecuencia de reinversión'),
    'Hàng tháng': ('Monthly', '每月', '毎月', '매월', 'Mensuelle', 'Mensual'),
    'Hàng quý': ('Quarterly', '每季度', '四半期ごと', '분기별', 'Trimestrielle', 'Trimestral'),
    '6 tháng một lần': ('Every 6 months', '每6个月', '半年ごと', '6개월마다', 'Semestrielle', 'Semestral'),
    'Hàng năm': ('Yearly', '每年', '毎年', '매년', 'Annuelle', 'Anual'),
    'Tính toán khoản tiết kiệm': ('Calculate deposit', '计算存款收益', '預金を計算', '예금 계산하기', 'Calculer le dépôt', 'Calcular depósito'),
    'Bảng lãi suất tham khảo': ('Reference interest rates', '参考利率表', '参考金利一覧', '참고 금리표', 'Barème des taux', 'Tasas de referencia'),
    'Kỳ hạn': ('Term', '期限', '期間', '기간', 'Durée', 'Plazo'),
    'Lãi suất năm': ('Annual rate', '年利率', '年利率', '연 이율', 'Taux annuel', 'Tasa anual'),
    'Số tiền gửi phải lớn hơn 0.': ('The deposit must be greater than 0.', '存款金额必须大于 0。', '預入金額は0より大きくしてください。', '예치 금액은 0보다 커야 합니다.', 'Le montant doit être supérieur à 0.', 'El monto debe ser mayor que 0.'),
    'Kết quả khoản tiết kiệm': ('Results', '计算结果', '計算結果', '계산 결과', 'Résultats', 'Resultados'),
    'Tiền gốc': ('Principal', '本金', '元本', '원금', 'Capital', 'Capital'),
    'Nhận khi đáo hạn': ('Paid at maturity', '到期实得', '満期受取額', '만기 수령액', 'Reçu à l’échéance', 'Recibido al vencimiento'),
    'Tổng giá trị nhận': ('Total received', '总计实得', '総受取額', '총 수령액', 'Total reçu', 'Total recibido'),
    'Ngày đáo hạn:': ('Maturity date:', '到期日：', '満期日：', '만기일:', 'Date d’échéance :', 'Fecha de vencimiento:'),
    'Tổng lãi nhận định kỳ:': ('Total periodic interest:', '累计定期利息：', '定期受取利息合計：', '정기 수령 총 이자:', 'Total intérêts périodiques :', 'Interés periódico total:'),
    'Biểu đồ tăng trưởng tài sản': ('Growth chart', '资产增长图', '資産推移グラフ', '자산 성장 차트', 'Graphique de croissance', 'Gráfico de crecimiento'),
    'Giá trị': ('Value', '金额', '金額', '금액', 'Valeur', 'Valor'),
    'Lịch tính lãi chi tiết': ('Interest schedule', '计息明细表', '利息明細', '이자 계산 상세', 'Calendrier des intérêts', 'Detalle de intereses'),
    'Kỳ': ('Period', '期数', '回', '회차', 'Période', 'Período'),
    'Từ ngày': ('From', '起始日', '開始日', '시작일', 'Du', 'Desde'),
    'Đến ngày': ('To', '结束日', '終了日', '종료일', 'Au', 'Hasta'),
    'Số ngày': ('Days', '天数', '日数', '일수', 'Jours', 'Días'),
    'Số dư đầu kỳ': ('Opening balance', '期初余额', '期首残高', '기초 잔액', 'Solde initial', 'Saldo inicial'),
    'Tiền lãi': ('Interest', '利息', '利息', '이자', 'Intérêts', 'Interés'),
    'Lãi đã trả': ('Interest paid', '已付利息', '支払済利息', '지급된 이자', 'Intérêts versés', 'Interés pagado'),
    'Số dư cuối kỳ': ('Closing balance', '期末余额', '期末残高', '기말 잔액', 'Solde final', 'Saldo final'),
    'Mô phỏng rút tiền trước hạn': ('Early withdrawal simulation', '提前支取模拟', '中途解約シミュレーション', '중도 해지 시뮬레이션', 'Simulation retrait anticipé', 'Simulación de retiro anticipado'),
    'Ngày muốn rút tiền': ('Withdrawal date', '支取日期', '解約予定日', '해지 예정일', 'Date de retrait', 'Fecha de retiro'),
    'Lãi suất rút trước hạn (%/năm)': ('Early withdrawal rate (%/year)', '提前支取利率 (%/年)', '中途解約利率 (%/年)', '중도 해지 금리 (%/년)', 'Taux anticipé (%/an)', 'Tasa anticipada (%/año)'),
    'Số ngày đã gửi': ('Days held', '已存天数', '預入日数', '예치 일수', 'Jours écoulés', 'Días transcurridos'),
    'Lãi ước tính': ('Estimated interest', '预计利息', '予想利息', '예상 이자', 'Intérêts estimés', 'Interés estimado'),
    'Tổng tiền ước tính': ('Estimated total', '预计总额', '予想合計額', '예상 총액', 'Total estimé', 'Total estimado'),
    'Quy định thực tế tùy thuộc hợp đồng của ngân hàng.': ('Actual terms depend on the bank contract.', '实际条款以银行合同为准。', '実際の条件は銀行契約に準じます。', '실제 규정은 은행 계약 조건에 따릅니다.', 'Les conditions réelles dépendent de la banque.', 'Las condiciones reales dependen del banco.'),

    # Tiết kiệm không kỳ hạn
    'Lãi tính theo số dư mỗi ngày (365 ngày/năm), cộng vào cuối tháng.': ('Interest accrues daily (365-day year) and is added at month end.', '按日余额计息（365天/年），月末结息。', '日次残高で計算（年365日）、月末に元本へ組入。', '일별 잔액 기준 계산(연 365일), 월말 원금 합산.', 'Intérêts calculés chaque jour (365 j/an), versés fin de mois.', 'Interés diario (365 días/año), sumado a fin de mes.'),
    'Số tiền ban đầu': ('Initial amount', '初始金额', '初期金額', '초기 금액', 'Montant initial', 'Monto inicial'),
    'Ngày bắt đầu': ('Start date', '开始日期', '開始日', '시작일', 'Date de début', 'Fecha de inicio'),
    'Thời gian mô phỏng (tháng)': ('Simulation length (months)', '模拟时长（月）', 'シミュレーション期間（月）', '시뮬레이션 기간 (개월)', 'Durée (mois)', 'Duración (meses)'),
    'Quản lý giao dịch': ('Transactions', '交易管理', '取引管理', '거래 관리', 'Gestion des transactions', 'Gestión de transacciones'),
    'Ngày giao dịch': ('Transaction date', '交易日期', '取引日', '거래일', 'Date de transaction', 'Fecha de transacción'),
    'Loại giao dịch': ('Transaction type', '交易类型', '取引種別', '거래 유형', 'Type de transaction', 'Tipo de transacción'),
    'Số tiền': ('Amount', '金额', '金額', '금액', 'Montant', 'Monto'),
    'Số tiền giao dịch': ('Transaction amount', '交易金额', '取引金額', '거래 금액', 'Montant de transaction', 'Monto de transacción'),
    'Gửi tiền': ('Deposit', '存入', '入金', '입금', 'Dépôt', 'Depósito'),
    'Rút tiền': ('Withdraw', '取出', '出金', '출금', 'Retrait', 'Retiro'),
    'Thêm giao dịch': ('Add transaction', '添加交易', '取引を追加', '거래 추가', 'Ajouter une transaction', 'Añadir transacción'),
    'Ngày giao dịch nằm ngoài thời gian mô phỏng.': ('The transaction date is outside the simulation period.', '交易日期超出模拟时间范围。', '取引日がシミュレーション期間外です。', '거래일이 시뮬레이션 기간을 벗어났습니다.', 'Date hors période de simulation.', 'Fecha fuera del período de simulación.'),
    'Số tiền giao dịch phải lớn hơn 0.': ('The amount must be greater than 0.', '交易金额必须大于 0。', '取引金額は0より大きくしてください。', '거래 금액은 0보다 커야 합니다.', 'Le montant doit être supérieur à 0.', 'El monto debe ser mayor que 0.'),
    'Đã thêm:': ('Added:', '已添加：', '追加しました：', '추가됨:', 'Ajouté :', 'Añadido:'),
    'Số tiền rút vượt quá số dư vào ngày': ('Withdrawal exceeds the balance on', '取款金额超过当日余额：', '出金額が残高を超えています：', '출금액이 잔액을 초과했습니다:', 'Retrait supérieur au solde le', 'El retiro supera el saldo el'),
    'Ngày': ('Date', '日期', '日付', '날짜', 'Date', 'Fecha'),
    'Xóa toàn bộ giao dịch': ('Delete all transactions', '清空所有交易', 'すべての取引を削除', '모든 거래 삭제', 'Tout supprimer', 'Eliminar todas las transacciones'),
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
    'Tiền gốc ban đầu': ('Initial principal', '初始本金', '当初元本', '초기 원금', 'Capital initial', 'Capital inicial'),
    'Biểu đồ biến động số dư': ('Balance chart', '余额变动图', '残高推移グラフ', '잔액 변동 차트', 'Évolution du solde', 'Evolución del saldo'),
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

    # Mục tiêu tiết kiệm
    'Số tiền mục tiêu': ('Target amount', '目标金额', '目標金額', '목표 금액', 'Montant cible', 'Monto objetivo'),
    'Số tiền đang có': ('Current amount', '当前已有金额', '現在の貯蓄額', '현재 보유 금액', 'Montant actuel', 'Monto actual'),
    'Tiết kiệm mỗi tháng': ('Monthly saving', '每月储蓄', '毎月の積立額', '매월 저축액', 'Épargne mensuelle', 'Ahorro mensual'),
    'Lợi suất kỳ vọng (%/năm)': ('Expected return (%/year)', '预期年化收益率 (%)', '想定利回り (%/年)', '예상 수익률 (%/년)', 'Rendement attendu (%/an)', 'Rendimiento esperado (%/año)'),
    'Tính kế hoạch tiết kiệm': ('Build savings plan', '制定储蓄计划', '貯蓄計画を作成', '저축 계획 계산', 'Calculer le plan', 'Calcular plan de ahorro'),
    'Mục tiêu phải lớn hơn 0.': ('The target must be greater than 0.', '目标金额必须大于 0。', '目標金額は0より大きくしてください。', '목표 금액은 0보다 커야 합니다.', 'L’objectif doit être supérieur à 0.', 'La meta debe ser mayor que 0.'),
    'Bạn đã đạt mục tiêu tiết kiệm!': ('You have reached your goal!', '您已达成储蓄目标！', '貯蓄目標を達成しました！', '저축 목표를 이미 달성했습니다!', 'Vous avez atteint votre objectif !', '¡Has alcanzado tu meta de ahorro!'),
    'Chưa thể đạt mục tiêu với kế hoạch này.': ('This plan cannot reach the goal.', '按当前计划无法达成目标。', 'この計画では目標に到達できません。', '현재 계획으로는 목표를 달성할 수 없습니다.', 'Impossible d’atteindre l’objectif ainsi.', 'Este plan no permite alcanzar la meta.'),
    'Dự kiến đạt mục tiêu sau': ('Goal reached in about', '预计达成目标需要', '目標達成までの目安：', '목표 달성 예상 기간:', 'Objectif atteint dans environ', 'Meta alcanzada en aprox.'),
    'Mục tiêu': ('Target', '目标', '目標', '목표', 'Objectif', 'Meta'),
    'Số dư dự kiến': ('Projected balance', '预计余额', '予想残高', '예상 잔액', 'Solde prévu', 'Saldo proyectado'),
    'Thời gian dự kiến': ('Estimated time', '预计时间', '予想期間', '예상 기간', 'Durée estimée', 'Tiempo estimado'),
    'Tiến độ hiện tại': ('Current progress', '当前进度', '現在の進捗', '현재 진행률', 'Progression actuelle', 'Progreso actual'),
    'Dự kiến tích lũy': ('Projected savings', '预计累计', '予想積立額', '예상 누적액', 'Épargne prévue', 'Ahorro proyectado'),
    'Kế hoạch từng tháng': ('Monthly plan', '每月计划表', '月別計画', '월별 계획', 'Plan mensuel', 'Plan mensual'),
    'Tiền góp': ('Contribution', '存入额', '積立額', '납입액', 'Versement', 'Aporte'),
    'Tổng số dư': ('Total balance', '总余额', '総残高', '총 잔액', 'Solde total', 'Saldo total'),

    # Ngoại tệ & Báo cáo
    'Dùng tỷ giá mẫu hoặc tỷ giá bạn đã sửa ở thanh bên.': ('Uses sample rates or the rates you edited in the sidebar.', '使用参考汇率或您在侧边栏修改的汇率。', '参考レートまたはサイドバーで編集したレートを使用します。', '샘플 환율 또는 사이드바에서 수정한 환율을 사용합니다.', 'Utilise les taux indicatifs ou modifiés dans le menu.', 'Usa tasas de muestra o editadas en el menú lateral.'),
    'Từ': ('From', '从', '変換元', '변환 전', 'De', 'De'),
    'Sang': ('To', '到', '変換先', '변환 후', 'Vers', 'A'),
    'bằng': ('equals', '等于', '＝', '=', 'égale', 'equivale a'),
    'Bảng tỷ giá đang dùng': ('Rates in use', '当前使用汇率表', '適用中のレート一覧', '적용 중인 환율표', 'Taux utilisés', 'Tasas en uso'),
    'Mã': ('Code', '代码', 'コード', '코드', 'Code', 'Código'),
    'Tên': ('Name', '名称', '名称', '이름', 'Nom', 'Nombre'),
    'VND cho 1 đơn vị': ('VND per 1 unit', '每单位折合 VND', '1単位あたり VND', '1단위당 VND', 'VND par unité', 'VND por 1 unidad'),
    'Tổng hợp Tiền gốc và Tiền lãi theo sản phẩm': ('Principal & Interest by product', '各产品本金与利息汇总', '商品別の元本・利息合計', '상품별 원금 및 이자 합계', 'Capital et intérêts par produit', 'Capital e intereses por producto'),
    'Chưa có kết quả mô phỏng để tạo báo cáo.': ('No simulation results to report yet.', '暂无模拟结果可生成报告。', 'レポートを作成するシミュレーション結果がありません。', '보고서를 생성할 시뮬레이션 결과가 없습니다.', 'Aucun résultat de simulation à exporter.', 'Sin resultados para generar informes.'),
    'Tải báo cáo CSV': ('Download report (CSV)', '下载 CSV 报告', 'CSVレポートをダウンロード', 'CSV 보고서 다운로드', 'Télécharger le rapport (CSV)', 'Descargar informe (CSV)'),
    'Ngày kết thúc': ('End date', '结束日期', '終了日', '종료일', 'Date de fin', 'Fecha de fin'),
    'Lịch sử giao dịch': ('Transaction history', '交易历史', '取引履歴', '거래 내역', 'Historique des transactions', 'Historial de transacciones'),
    'Tải lịch sử giao dịch': ('Download transactions', '下载交易记录', '取引履歴をダウンロード', '거래 내역 다운로드', 'Télécharger les transactions', 'Descargar transacciones'),
    'Chưa có giao dịch nào.': ('No transactions yet.', '暂无交易记录。', '取引はまだありません。', '거래 내역이 없습니다.', 'Aucune transaction.', 'Sin transacciones.'),
    'Lịch sử thay đổi lãi suất': ('Rate change history', '利率变更历史', '金利変更履歴', '금리 변경 내역', 'Historique des taux', 'Historial de tasas'),
    'Tải lịch sử lãi suất': ('Download rate history', '下载利率记录', '金利履歴をダウンロード', '금리 내역 다운로드', 'Télécharger l’historique', 'Descargar historial de tasas'),
    'Chưa có thay đổi lãi suất.': ('No rate changes yet.', '暂无利率变更记录。', '金利変更はまだありません。', '금리 변경 내역이 없습니다.', 'Aucun changement de taux.', 'Sin cambios de tasa.'),
    'Chưa có dữ liệu.': ('No data yet.', '暂无数据。', 'データがありません。', '데이터가 없습니다.', 'Aucune donnée.', 'Sin datos.'),
    'Ví dụ: 10000, 10.000 hoặc 1.234,50': ('Example: 10000, 10.000 or 1.234,50', '示例：10000、10.000 或 1.234,50', '例：10000、10.000 または 1.234,50', '예: 10000, 10.000 또는 1.234,50', 'Ex. : 10000, 10.000 ou 1.234,50', 'Ej.: 10000, 10.000 o 1.234,50'),
    'Vui lòng nhập số tiền lớn hơn 0 nếu cần.': ('Enter an amount greater than 0 if needed.', '如有需要请输入大于 0 的金额。', '必要に応じて0より大きい金額を入力してください。', '필요시 0보다 큰 금액을 입력하세요.', 'Entrez un montant supérieur à 0.', 'Ingresa un monto mayor a 0.'),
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
        'SAVORA 4.3 | A financial simulation for learning. SAVORA is not a bank and handles no real money.',
        'SAVORA 4.3 | 仅供学习使用的金融模拟工具。SAVORA 不是银行，不涉及真实资金交易。',
        'SAVORA 4.3 | 学習用の金融シミュレーションです。SAVORAは銀行ではなく実際のお金は扱いません。',
        'SAVORA 4.3 | 학습용 금융 시뮬레이션입니다. SAVORA는 은행이 아니며 실제 자금을 거래하지 않습니다.',
        'SAVORA 4.3 | Simulation financière éducative. SAVORA n’est pas une banque et ne gère pas d’argent réel.',
        'SAVORA 4.3 | Simulación financiera educativa. SAVORA no es un banco ni maneja dinero real.'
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


def T(chuoi):
    """Dịch nhãn sang ngôn ngữ đang chọn, giữ nguyên hậu tố ' (USD)' và tự xử lý 'X tháng'."""
    nn = st.session_state.get("ngon_ngu", "vi")
    if not isinstance(chuoi, str) or nn == "vi":
        if chuoi == "Cảnh báo ngoại tệ":
            return "Lãi suất mẫu trong app là mô phỏng theo VND; thực tế tiền gửi USD tại Việt Nam có lãi suất 0%/năm."
        if chuoi == "Chân trang":
            return "SAVORA 4.3 | Mô phỏng tài chính phục vụ học tập. SAVORA không phải ngân hàng và không thực hiện giao dịch tiền thật."
        return chuoi

    idx = CHI_SO_NN.get(nn, 0)
    if chuoi in DICH:
        return DICH[chuoi][idx]

    goc, dau, duoi = chuoi.rpartition(" (")
    if dau and goc in DICH:
        return DICH[goc][idx] + dau + duoi

    if chuoi.endswith(" tháng"):
        so = chuoi[:-6]
        don_vi = DICH["tháng"][idx]
        return f"{so}{don_vi}" if nn in ("zh", "ja", "ko") else f"{so} {don_vi}"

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
                        f"{T('Số tiền rút vượt quá số dư vào ngày')} {ngay.strftime('%d/%m/%Y')}"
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
# 6. MÁY TÍNH MỤC TIÊU & HÀM NẠP / ĐẶT LẠI DỮ LIỆU DEMO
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


def nap_du_lieu_mau():
    """Nạp sẵn dữ liệu mô phỏng đầy đủ để thuyết trình nhanh."""
    hom_nay = date.today()
    giao_dich_mau = [
        {"ngay": hom_nay + timedelta(days=15), "loai": "Gửi tiền", "so_tien": 15_000_000},
        {"ngay": hom_nay + timedelta(days=45), "loai": "Gửi tiền", "so_tien": 10_000_000},
        {"ngay": hom_nay + timedelta(days=75), "loai": "Rút tiền", "so_tien": 8_000_000},
        {"ngay": hom_nay + timedelta(days=120), "loai": "Gửi tiền", "so_tien": 20_000_000},
        {"ngay": hom_nay + timedelta(days=165), "loai": "Rút tiền", "so_tien": 5_000_000},
    ]
    doi_lai_mau = [
        {"ngay": hom_nay + timedelta(days=90), "lai_suat": 0.75},
    ]

    st.session_state.giao_dich = giao_dich_mau
    st.session_state.thay_doi_lai_suat = doi_lai_mau
    st.session_state.ket_qua_co_ky_han = tinh_co_ky_han(
        150_000_000, 5.5, hom_nay, 12, "Tái tục cả gốc và lãi", "Hàng tháng"
    )
    st.session_state.ket_qua_khong_ky_han = tinh_khong_ky_han(
        50_000_000, 0.5, hom_nay, 12, giao_dich_mau, doi_lai_mau
    )
    st.session_state.ket_qua_so_sanh = {
        "goc": 100_000_000,
        "ckh": tinh_co_ky_han(100_000_000, 5.5, hom_nay, 12, "Nhận lãi cuối kỳ", "Hàng tháng"),
        "kkh": tinh_khong_ky_han(100_000_000, 0.5, hom_nay, 12, [], []),
    }
    st.session_state.ket_qua_muc_tieu = tinh_muc_tieu(250_000_000, 60_000_000, 6_000_000, 5.5)
    st.session_state.hien_so_du = True
    st.session_state.thong_bao_demo = "Đã nạp dữ liệu mẫu thành công!"


def dat_lai_du_lieu():
    """Xóa toàn bộ dữ liệu mô phỏng về trạng thái ban đầu."""
    st.session_state.giao_dich = []
    st.session_state.thay_doi_lai_suat = []
    st.session_state.ket_qua_co_ky_han = None
    st.session_state.ket_qua_khong_ky_han = None
    st.session_state.ket_qua_so_sanh = None
    st.session_state.ket_qua_muc_tieu = None
    st.session_state.hien_so_du = False
    st.session_state.thong_bao_demo = "Đã đặt lại toàn bộ dữ liệu."


# ============================================================
# 7. THANH ĐIỀU HƯỚNG (SIDEBAR NAVIGATION KHÔNG XUỐNG HÀNG)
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
    st.markdown(
        f'<div class="sidebar-brand">{LOGO_SVG}'
        f'<span class="sidebar-brand-title">SAVORA</span></div>'
        f'<div class="sidebar-brand-sub">{T("Nền tảng quản lý tài chính cá nhân")}</div>',
        unsafe_allow_html=True
    )

    st.markdown(
        f'<div class="nav-section-header"><span>📁 &nbsp;{T("Danh mục")}</span><span>⌃</span></div>',
        unsafe_allow_html=True
    )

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

    # Khu vực điều khiển nhanh cho buổi thuyết trình
    st.markdown(
        f'<div class="nav-section-header"><span>✨ &nbsp;{T("Chế độ demo")}</span></div>',
        unsafe_allow_html=True
    )
    st.button(
        T("Nạp dữ liệu mẫu"),
        icon=":material/auto_awesome:",
        key="demo_load_sb",
        on_click=nap_du_lieu_mau,
        use_container_width=True
    )
    st.button(
        T("Đặt lại dữ liệu"),
        icon=":material/restart_alt:",
        key="demo_reset_sb",
        on_click=dat_lai_du_lieu,
        use_container_width=True
    )

    st.divider()

    MA_TIEN = st.selectbox(
        T("Loại tiền tệ"),
        list(NGOAI_TE),
        format_func=lambda m: f"{m} - {T(NGOAI_TE[m]['ten'])}",
        key="ma_tien"
    )

    if MA_TIEN != "VND":
        TY_GIA = st.number_input(
            f"{T('Tỷ giá')}: 1 {MA_TIEN} = ? VND",
            min_value=0.01,
            value=st.session_state.ty_gia[MA_TIEN],
            step=1.0,
            key=f"ty_gia_{MA_TIEN}"
        )
        st.session_state.ty_gia[MA_TIEN] = TY_GIA
        st.caption(T("Tỷ giá mẫu, không cập nhật tự động."))

    st.selectbox(
        "🌐 Language / Ngôn ngữ",
        list(NGON_NGU.keys()),
        key="ngon_ngu",
        format_func=lambda ma: NGON_NGU[ma]
    )
    st.caption(T("Phiên bản SAVORA 4.3"))

# Hiện thông báo nhanh khi bấm Nạp mẫu / Đặt lại
if st.session_state.thong_bao_demo:
    st.toast(T(st.session_state.thong_bao_demo), icon="✨")
    st.session_state.thong_bao_demo = None

trang = st.session_state.trang

if MA_TIEN != "VND":
    st.warning(f"[{MA_TIEN}] {T('Cảnh báo ngoại tệ')}")


# ============================================================
# 8. TỔNG QUAN
# ============================================================

if trang == "Tổng quan":

    ckh = st.session_state.ket_qua_co_ky_han
    kkh = st.session_state.ket_qua_khong_ky_han
    du_ckh = ckh["tong_nhan"] if ckh else 0
    du_kkh = kkh["so_du"] if kkh else 0
    tong_lai = (ckh["tong_lai"] if ckh else 0) + (kkh["tong_lai"] if kkh else 0)
    tong_goc = (ckh["tien_goc"] if ckh else 0) + (kkh["tien_goc"] if kkh else 0)

    col_head, col_toggle = st.columns([4, 1.3])
    with col_head:
        st.markdown(
            f'<div class="greeting-sub">👋 {T("Chào mừng trở lại,")}</div>'
            f'<div class="greeting-title">{T("Tài khoản mô phỏng SAVORA")}</div>',
            unsafe_allow_html=True
        )
    with col_toggle:
        st.write("")
        hien = st.toggle(T("Hiện số dư"), key="hien_so_du")

    so_du_hien = dinh_dang_tien(du_ckh + du_kkh) if hien else "•••••••••"

    st.markdown(
        f"""
        <div class="hero-balance">
            <div class="hero-balance-content">
                <div class="hero-title">{T("Tài khoản mô phỏng SAVORA")}</div>
                <div class="hero-status">{T("Trạng thái: Đang hoạt động")}</div>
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

    st.markdown(f'<div class="section-title">{T("Chức năng ưa thích")}</div>', unsafe_allow_html=True)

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

    st.markdown(f'<div class="section-title">{T("Biểu đồ phân tích tài sản")}</div>', unsafe_allow_html=True)
    if ckh or kkh:
        col_chart1, col_chart2 = st.columns([1.15, 1], gap="medium")

        with col_chart1:
            with st.container(border=True):
                st.markdown(
                    f'<div class="chart-title">{T("Cơ cấu Tiền gốc & Tiền lãi")} ({MA_TIEN})</div>',
                    unsafe_allow_html=True
                )
                cot_x = T("Hạng mục")
                cot_y = f"{T('Giá trị')} ({MA_TIEN})"
                st.bar_chart(
                    {
                        cot_x: [T("Tiền gốc"), T("Tổng tiền lãi")],
                        cot_y: [quy_doi(tong_goc), quy_doi(tong_lai)]
                    },
                    x=cot_x,
                    y=cot_y,
                    color=MAU_BIEU_DO,
                    height=260
                )

        with col_chart2:
            with st.container(border=True):
                st.markdown(
                    f'<div class="chart-title">{T("Xu hướng tăng trưởng tài sản")} ({MA_TIEN})</div>',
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
            st.caption(T("Hãy mô phỏng ít nhất một khoản Tiết kiệm có kỳ hạn hoặc Không kỳ hạn để xem biểu đồ phân tích tài sản tại đây."))
            st.button(
                T("Nạp dữ liệu mẫu"),
                icon=":material/auto_awesome:",
                key="demo_load_ov",
                type="primary",
                on_click=nap_du_lieu_mau
            )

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
        st.success(f"{T('Ngày đáo hạn:')} {kq['ngay_dao_han'].strftime('%d/%m/%Y')}")

        if kq["cach_tra_lai"] == "Nhận lãi hàng tháng":
            st.info(f"{T('Tổng lãi nhận định kỳ:')} {dinh_dang_tien(kq['lai_da_tra'])}")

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
                f"{T('Số tiền giao dịch')} ({MA_TIEN})",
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
                st.success(f"{T('Đã thêm:')} {T(loai_gd)} {dinh_dang_tien(so_vnd)}")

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
            st.success(f"{T('Gửi có kỳ hạn cao hơn')} {dinh_dang_tien(chenh)}.")
        elif chenh < 0:
            st.info(f"{T('Gửi không kỳ hạn cao hơn')} {dinh_dang_tien(-chenh)}.")
        else:
            st.info(T("Hai phương án có giá trị tương đương."))

        with st.container(border=True):
            st.markdown(
                f'<div class="chart-title">{T("Biểu đồ so sánh tổng giá trị nhận được")} ({MA_TIEN})</div>',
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
                f'<div class="chart-title">{T("Tăng trưởng Lãi đơn vs Lãi kép theo thời gian")} ({MA_TIEN})</div>',
                unsafe_allow_html=True
            )
            st.line_chart(
                {
                    T("Lãi đơn"): ds_don,
                    T("Lãi kép"): ds_kep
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
            st.success(f"{T('Dự kiến đạt mục tiêu sau')} {T(str(kq['so_thang']) + ' tháng')}.")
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
        f"{viet_so(so, NGOAI_TE[tu]['le'])} {tu} {T('bằng')}",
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
                f'<div class="chart-title">{T("Tổng hợp Tiền gốc và Tiền lãi theo sản phẩm")} ({MA_TIEN})</div>',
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
st.caption(f"💎 {T('Chân trang')}")
