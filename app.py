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

/* Sidebar cố định 270px, thu gọn lề ngang để chữ danh mục luôn trên 1 dòng */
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

/* Tiêu đề nhóm Danh mục trong Sidebar */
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
    # Menu & Sidebar
    'Tổng quan': ('Overview', '总览', '概要', '개요', 'Aperçu', 'Resumen'),
    'Tiết kiệm có kỳ hạn': ('Term deposit', '定期存款', '定期預金', '정기예금', 'Dépôt à terme', 'Plazo fijo'),
    'Tiết kiệm không kỳ hạn': ('Demand deposit', '活期存款', '普通預金', '자유입출금', 'Dépôt à vue', 'A la vista'),
    'So sánh tiết kiệm': ('Compare savings', '储蓄对比', '預金比較', '예금 비교', 'Comparer', 'Comparar ahorro'),
    'Mục tiêu tiết kiệm': ('Savings goal', '储蓄目标', '貯蓄目標', '저축 목표', 'Objectif épargne', 'Meta de ahorro'),
    'Quy đổi ngoại tệ': ('Currency converter', '货币换算', '通貨換算', '환율 계산', 'Devises', 'Conversor divisas'),
    'Báo cáo tài chính': ('Financial report', '财务报表', '財務レポート', '재무 보고서', 'Rapport financier', 'Informe financiero'),
    'Danh mục': ('Categories', '菜单目录', 'メニュー', '카테고리', 'Catégories', 'Categorías'),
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
    'Gửi không kỳ hạn cao hơn': ('Demand
