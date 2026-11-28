
import streamlit as st
from datetime import date, timedelta
import calendar
import html

# =========================================================
# SAVORA 2.2
# STREAMLIT ONLY - NO PANDAS - NO PLOTLY
# =========================================================

st.set_page_config(
    page_title="SAVORA | Digital Savings",
    page_icon="💎",
    layout="wide"
)

# =========================================================
# 1. THEME
# =========================================================

st.markdown("""
<style>
/* Main background */
.stApp {
    background: #F4F7FB !important;
    color: #172B4D !important;
}

[data-testid="stAppViewContainer"] {
    background: #F4F7FB !important;
}

.block-container {
    max-width: 1400px;
    padding-top: 2rem;
}

/* Text */
h1, h2, h3, h4, p, label,
.stMarkdown, .stCaption {
    color: #172B4D !important;
}

[data-testid="stCaptionContainer"] p {
    color: #58677C !important;
}

/* Sidebar */
[data-testid="stSidebar"] {
    background: #FFFFFF !important;
    border-right: 1px solid #DFE5ED;
}

[data-testid="stSidebar"] * {
    color: #172B4D !important;
}

/* Input fields */
.stTextInput input,
.stNumberInput input,
.stDateInput input,
[data-baseweb="select"] > div {
    background: #FFFFFF !important;
    color: #172B4D !important;
    border: 1px solid #CBD5E1 !important;
    border-radius: 8px !important;
}

/* Dropdown */
[data-baseweb="menu"],
[data-baseweb="popover"] {
    background: #FFFFFF !important;
}

[data-baseweb="menu"] * {
    color: #172B4D !important;
}

/* Metrics */
[data-testid="stMetric"] {
    background: #FFFFFF !important;
    border: 1px solid #DFE5ED;
    border-radius: 13px;
    padding: 18px;
}

[data-testid="stMetricLabel"],
[data-testid="stMetricLabel"] p {
    color: #58677C !important;
}

[data-testid="stMetricValue"] {
    color: #142B49 !important;
}

/* Buttons */
.stButton button,
.stDownloadButton button {
    background: #142B49 !important;
    color: #FFFFFF !important;
    border: 1px solid #142B49 !important;
    border-radius: 9px !important;
    font-weight: 600 !important;
}

.stButton button p,
.stDownloadButton button p {
    color: #FFFFFF !important;
}

.stButton button:hover {
    background: #087F68 !important;
    border-color: #087F68 !important;
}

/* Radio and checkbox */
[data-testid="stRadio"] label,
[data-testid="stCheckbox"] label {
    color: #172B4D !important;
}

/* Alerts */
[data-testid="stAlert"] {
    border-radius: 10px;
}

/* Table */
[data-testid="stTable"] {
    background: #FFFFFF;
}

/* Divider */
hr {
    border-color: #DFE5ED !important;
}

/* Custom components */
.savora-brand {
    font-size: 29px;
    font-weight: 800;
    color: #142B49 !important;
    letter-spacing: 1px;
}

.savora-sub {
    font-size: 10px;
    color: #58677C !important;
    letter-spacing: 2px;
}

.hero {
    background: #142B49;
    padding: 28px;
    border-radius: 16px;
    margin-bottom: 22px;
}

.hero h2 {
    color: #FFFFFF !important;
    font-size: 27px;
}

.hero p {
    color: #E2E8F0 !important;
}

.hero small {
    color: #D5E1EF !important;
}

.stat-card {
    background: #FFFFFF;
    padding: 20px;
    border: 1px solid #DFE5ED;
    border-radius: 13px;
    min-height: 112px;
}

.stat-label {
    font-size: 12px;
    color: #58677C !important;
}

.stat-value {
    font-size: 21px;
    font-weight: 750;
    color: #142B49 !important;
    margin-top: 9px;
    overflow-wrap: anywhere;
}

.stat-green {
    color: #087F68 !important;
}

.panel {
    background: #FFFFFF;
    border: 1px solid #DFE5ED;
    border-radius: 13px;
    padding: 20px;
    margin-bottom: 12px;
}

.panel-title {
    font-size: 16px;
    font-weight: 700;
    color: #142B49 !important;
}

.panel-text {
    font-size: 13px;
    color: #58677C !important;
}

.rate-number {
    color: #087F68 !important;
    font-weight: 700;
}

</style>
""", unsafe_allow_html=True)


# =========================================================
# 2. DATA
# =========================================================

FIXED_RATES = {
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

if "transactions" not in st.session_state:
    st.session_state.transactions = []

if "rate_changes" not in st.session_state:
    st.session_state.rate_changes = []

if "fixed_result" not in st.session_state:
    st.session_state.fixed_result = None

if "flex_result" not in st.session_state:
    st.session_state.flex_result = None

if "goal_target" not in st.session_state:
    st.session_state.goal_target = 200_000_000


# =========================================================
# 3. HELPER FUNCTIONS
# =========================================================

def money(value):
    return f"{value:,.0f} VND"


def add_months(d, months):
    index = d.month - 1 + months
    year = d.year + index // 12
    month = index % 12 + 1
    day = min(
        d.day,
        calendar.monthrange(year, month)[1]
    )
    return date(year, month, day)


def stat_card(label, value, green=False):
    color_class = "stat-green" if green else ""
    st.markdown(
        f"""
        <div class="stat-card">
            <div class="stat-label">{html.escape(str(label))}</div>
            <div class="stat-value {color_class}">
                {html.escape(str(value))}
            </div>
        </div>
        """,
        unsafe_allow_html=True
    )


def html_table(headers, rows):
    """Render a readable table without Pandas."""
    header_html = "".join(
        f"<th>{html.escape(str(h))}</th>"
        for h in headers
    )

    body_html = ""

    for row in rows:
        cells = "".join(
            f"<td>{html.escape(str(cell))}</td>"
            for cell in row
        )
        body_html += f"<tr>{cells}</tr>"

    st.markdown(
        f"""
        <div style="overflow-x:auto;background:#FFFFFF;
                    border:1px solid #DFE5ED;border-radius:10px;">
        <table style="width:100%;border-collapse:collapse;
                      color:#172B4D;font-size:13px;">
        <thead>
        <tr style="background:#EDF2F7;color:#142B49;">
        {header_html}
        </tr>
        </thead>
        <tbody>{body_html}</tbody>
        </table>
        </div>
        <style>
        table th, table td {{
            padding:12px;
            text-align:left;
            border-bottom:1px solid #E5EAF0;
            color:#172B4D;
            white-space:nowrap;
        }}
        table th {{
            font-weight:700;
        }}
        </style>
        """,
        unsafe_allow_html=True
    )


def svg_chart(series, title, labels=None):
    """
    Draw a responsive SVG line chart.
    series = list of dictionaries:
      {"name": ..., "values": [...], "color": ...}
    """

    if not series:
        st.info("No chart data available.")
        return

    all_values = [
        v
        for item in series
        for v in item["values"]
    ]

    if not all_values:
        st.info("No chart data available.")
        return

    width = 900
    height = 340
    left = 90
    right = 30
    top = 35
    bottom = 55

    plot_width = width - left - right
    plot_height = height - top - bottom

    minimum = min(all_values)
    maximum = max(all_values)

    if maximum == minimum:
        maximum += 1

    padding = (maximum - minimum) * 0.12
    minimum -= padding
    maximum += padding

    def x_position(index, count):
        if count <= 1:
            return left
        return left + index * plot_width / (count - 1)

    def y_position(value):
        return (
            top
            + (maximum - value)
            / (maximum - minimum)
            * plot_height
        )

    svg = [
        f'<svg viewBox="0 0 {width} {height}" '
        f'width="100%" xmlns="http://www.w3.org/2000/svg">'
    ]

    # Grid lines and labels

    for i in range(5):

        y = top + i * plot_height / 4
        value = maximum - i * (maximum - minimum) / 4

        svg.append(
            f'<line x1="{left}" y1="{y}" '
            f'x2="{width-right}" y2="{y}" '
            'stroke="#E5EAF0" stroke-width="1"/>'
        )

        svg.append(
            f'<text x="{left-10}" y="{y+4}" '
            'font-size="11" text-anchor="end" fill="#58677C">'
            f'{value/1000000:,.1f}M</text>'
        )

    # Series

    for item in series:

        values = item["values"]
        points = []

        for i, value in enumerate(values):
            x = x_position(i, len(values))
            y = y_position(value)
            points.append(f"{x},{y}")

        svg.append(
            f'<polyline points="{" ".join(points)}" '
            f'fill="none" stroke="{item["color"]}" '
            'stroke-width="3" stroke-linecap="round" '
            'stroke-linejoin="round"/>'
        )

        for i, value in enumerate(values):

            x = x_position(i, len(values))
            y = y_position(value)

            svg.append(
                f'<circle cx="{x}" cy="{y}" r="4" '
                f'fill="{item["color"]}"/>'
            )

    # X-axis labels

    if labels:

        count = len(labels)

        step = max(1, math.ceil(count / 7))

        for i in range(0, count, step):

            x = x_position(i, count)

            svg.append(
                f'<text x="{x}" y="{height-20}" '
                'font-size="11" text-anchor="middle" '
                'fill="#58677C">'
                f'{html.escape(str(labels[i]))}</text>'
            )

        if count > 1 and (count - 1) % step != 0:

            x = x_position(count - 1, count)

            svg.append(
                f'<text x="{x}" y="{height-20}" '
                'font-size="11" text-anchor="middle" '
                'fill="#58677C">'
                f'{html.escape(str(labels[-1]))}</text>'
            )

    svg.append("</svg>")

    st.markdown(
        f"""
        <div class="panel">
            <div class="panel-title">{html.escape(title)}</div>
            {''.join(svg)}
        </div>
        """,
        unsafe_allow_html=True
    )


def fixed_calculation(
    principal,
    rate,
    start,
    months,
    method,
    frequency
):

    maturity = add_months(start, months)

    interval = 12 // frequency

    balance = principal
    interest_total = 0
    interest_paid = 0

    rows = []
    chart_values = [principal]
    chart_labels = [start.strftime("%d/%m")]

    current = start
    period = 0

    while current < maturity:

        next_date = min(
            add_months(current, interval),
            maturity
        )

        days = (next_date - current).days

        opening = balance

        if method == "Reinvest interest":

            interest = balance * (
                (1 + rate / frequency)
                ** (frequency * days / 365) - 1
            )

            balance += interest

        else:

            interest = principal * rate * days / 365

            if method == "Monthly payout":
                interest_paid += interest

        interest_total += interest
        period += 1

        rows.append([
            period,
            current.strftime("%d/%m/%Y"),
            next_date.strftime("%d/%m/%Y"),
            days,
            money(opening),
            money(interest),
            money(interest if method == "Monthly payout" else 0),
            money(balance)
        ])

        chart_values.append(balance)
        chart_labels.append(next_date.strftime("%d/%m"))

        current = next_date

    if method == "Reinvest interest":
        maturity_amount = balance
        total_received = balance

    elif method == "Monthly payout":
        maturity_amount = principal
        total_received = principal + interest_paid

    else:
        maturity_amount = principal + interest_total
        total_received = maturity_amount

    return {
        "principal": principal,
        "rate": rate * 100,
        "term": months,
        "start": start,
        "maturity": maturity,
        "method": method,
        "interest": interest_total,
        "paid": interest_paid,
        "maturity_amount": maturity_amount,
        "total": total_received,
        "rows": rows,
        "chart_values": chart_values,
        "chart_labels": chart_labels
    }


def flexible_calculation(
    principal,
    rate,
    start,
    months,
    transactions,
    rate_changes
):

    end = add_months(start, months)

    tx_map = {}

    for tx in transactions:
        tx_map.setdefault(tx["date"], []).append(tx)

    rate_map = {}

    for change in rate_changes:
        rate_map[change["date"]] = change["rate"] / 100

    balance = principal
    current_rate = rate
    accrued = 0
    total_interest = 0

    daily_rows = []
    monthly_rows = []

    chart_values = [principal]
    chart_labels = [start.strftime("%d/%m")]

    monthly = {}

    current = start

    while current < end:

        if current in rate_map:
            current_rate = rate_map[current]

        opening = balance
        deposits = 0
        withdrawals = 0

        for tx in tx_map.get(current, []):

            amount = tx["amount"]

            if tx["type"] == "Deposit":

                balance += amount
                deposits += amount

            else:

                if amount > balance:
                    raise ValueError(
                        "Withdrawal exceeds balance on "
                        + current.strftime("%d/%m/%Y")
                    )

                balance -= amount
                withdrawals += amount

        interest = balance * current_rate / 365

        accrued += interest
        total_interest += interest

        month_end = (
            current.day == calendar.monthrange(
                current.year,
                current.month
            )[1]
        )

        final_day = current == end - timedelta(days=1)

        credited = 0

        if month_end or final_day:

            credited = accrued
            balance += accrued
            accrued = 0

        month_key = current.strftime("%Y-%m")

        if month_key not in monthly:

            monthly[month_key] = {
                "deposits": 0,
                "withdrawals": 0,
                "interest": 0,
                "credited": 0,
                "balance": balance
            }

        monthly[month_key]["deposits"] += deposits
        monthly[month_key]["withdrawals"] += withdrawals
        monthly[month_key]["interest"] += interest
        monthly[month_key]["credited"] += credited
        monthly[month_key]["balance"] = balance

        daily_rows.append([
            current.strftime("%d/%m/%Y"),
            money(opening),
            money(deposits),
            money(withdrawals),
            money(interest),
            money(credited),
            money(balance),
            f"{current_rate*100:.2f}%"
        ])

        if month_end or final_day:
            chart_values.append(balance)
            chart_labels.append(current.strftime("%d/%m"))

        current += timedelta(days=1)

    for month, values in monthly.items():

        monthly_rows.append([
            month,
            money(values["deposits"]),
            money(values["withdrawals"]),
            money(values["interest"]),
            money(values["credited"]),
            money(values["balance"])
        ])

    return {
        "principal": principal,
        "rate": rate * 100,
        "duration": months,
        "start": start,
        "end": end,
        "interest": total_interest,
        "balance": balance,
        "daily_rows": daily_rows,
        "monthly_rows": monthly_rows,
        "chart_values": chart_values,
        "chart_labels": chart_labels
    }


# =========================================================
# 4. SIDEBAR
# =========================================================

with st.sidebar:

    st.markdown(
        '<div class="savora-brand">SAVORA.</div>',
        unsafe_allow_html=True
    )

    st.markdown(
        '<div class="savora-sub">DIGITAL SAVINGS PLATFORM</div>',
        unsafe_allow_html=True
    )

    st.divider()

    page = st.radio(
        "MAIN MENU",
        [
            "Dashboard",
            "Fixed-term Savings",
            "Non-term Savings",
            "Comparison",
            "Savings Goal",
            "Reports"
        ]
    )

    st.divider()

    st.markdown("**PLATFORM STATUS**")
    st.success("Demo Mode")
    st.caption("Currency: VND")
    st.caption("Version 2.2")


# =========================================================
# 5. DASHBOARD
# =========================================================

if page == "Dashboard":

    st.markdown("""
    <div class="hero">
        <h2>Welcome to SAVORA</h2>
        <p>Your savings. Your future. Your financial control.</p>
        <small>Digital Savings Management</small>
    </div>
    """, unsafe_allow_html=True)

    fixed = st.session_state.fixed_result
    flexible = st.session_state.flex_result

    fixed_balance = fixed["total"] if fixed else 0
    flex_balance = flexible["balance"] if flexible else 0

    total_balance = fixed_balance + flex_balance

    fixed_interest = fixed["interest"] if fixed else 0
    flex_interest = flexible["interest"] if flexible else 0

    total_interest = fixed_interest + flex_interest

    st.subheader("Financial Overview")

    a, b, c = st.columns(3)

    with a:
        stat_card("TOTAL SAVINGS", money(total_balance))

    with b:
        stat_card(
            "TOTAL INTEREST EARNED",
            money(total_interest),
            True
        )

    with c:
        stat_card("ACTIVE PRODUCTS", int(bool(fixed)) + int(bool(flexible)))

    st.write("")

    a, b = st.columns(2)

    with a:
        stat_card("FIXED-TERM BALANCE", money(fixed_balance))

    with b:
        stat_card("NON-TERM BALANCE", money(flex_balance))

    st.divider()

    st.subheader("Savings Products")

    a, b = st.columns(2)

    with a:
        st.markdown("""
        <div class="panel">
            <div class="panel-title">🔒 Fixed-term Savings</div>
            <p class="panel-text">
                Stable interest rates and a predefined maturity date.
                Suitable for planned savings.
            </p>
            <span class="rate-number">Predictable returns</span>
        </div>
        """, unsafe_allow_html=True)

    with b:
        st.markdown("""
        <div class="panel">
            <div class="panel-title">💧 Non-term Savings</div>
            <p class="panel-text">
                Flexible deposits and withdrawals with daily interest
                calculation.
            </p>
            <span class="rate-number">Flexible access</span>
        </div>
        """, unsafe_allow_html=True)

    if total_balance > 0:

        st.subheader("Portfolio Allocation")

        fixed_pct = fixed_balance / total_balance * 100
        flex_pct = flex_balance / total_balance * 100

        st.markdown(
            f"""
            <div class="panel">
                <div style="display:flex;justify-content:space-between;
                            color:#172B4D;font-size:13px;">
                    <b>Fixed-term</b><b>{fixed_pct:.1f}%</b>
                </div>
                <div style="height:13px;background:#E5EAF0;
                            border-radius:10px;margin:8px 0 15px;">
                    <div style="height:13px;width:{fixed_pct}%;
                                background:#142B49;border-radius:10px;">
                    </div>
                </div>
                <div style="display:flex;justify-content:space-between;
                            color:#172B4D;font-size:13px;">
                    <b>Non-term</b><b>{flex_pct:.1f}%</b>
                </div>
                <div style="height:13px;background:#E5EAF0;
                            border-radius:10px;margin:8px 0;">
                    <div style="height:13px;width:{flex_pct}%;
                                background:#087F68;border-radius:10px;">
                    </div>
                </div>
            </div>
            """,
            unsafe_allow_html=True
        )


# =========================================================
# 6. FIXED-TERM
# =========================================================

elif page == "Fixed-term Savings":

    st.title("Fixed-term Savings")

    st.caption("Fixed interest rate deposit management.")

    st.info(
        "Interest rates below are illustrative data. "
        "They are not live bank rates."
    )

    left, right = st.columns([1, 1.3])

    with left:

        st.subheader("Deposit Configuration")

        principal = st.number_input(
            "Deposit Amount (VND)",
            min_value=1000.0,
            value=100_000_000.0,
            step=1_000_000.0,
            key="fp"
        )

        start = st.date_input(
            "Start Date",
            date.today(),
            key="fs"
        )

        term = st.selectbox(
            "Deposit Term",
            list(FIXED_RATES.keys()),
            format_func=lambda x: f"{x} months",
            key="ft"
        )

        rate = st.number_input(
            "Interest Rate (% / year)",
            min_value=0.0,
            max_value=100.0,
            value=float(FIXED_RATES[term]),
            step=0.1,
            key="fr"
        )

        method = st.selectbox(
            "Interest Payment",
            [
                "At maturity",
                "Monthly payout",
                "Reinvest interest"
            ]
        )

        frequency = st.selectbox(
            "Reinvestment Frequency",
            [12, 4, 2, 1],
            format_func=lambda x: {
                12: "Monthly",
                4: "Quarterly",
                2: "Semi-annually",
                1: "Annually"
            }[x],
            disabled=method != "Reinvest interest"
        )

        run = st.button(
            "Calculate Deposit",
            type="primary",
            use_container_width=True
        )

    with right:

        st.subheader("Interest Rate Table")

        rate_rows = [
            [f"{k} months", f"{v:.2f}%"]
            for k, v in FIXED_RATES.items()
        ]

        html_table(
            ["Deposit Term", "Annual Interest Rate"],
            rate_rows
        )

        st.markdown("""
        <div class="panel">
            <div class="panel-title">Product Features</div>
            <p class="panel-text">
                • Fixed annual interest rate<br>
                • Defined maturity date<br>
                • Periodic interest payout<br>
                • Interest reinvestment simulation<br>
                • Early withdrawal estimation
            </p>
        </div>
        """, unsafe_allow_html=True)

    if run:

        st.session_state.fixed_result = fixed_calculation(
            principal,
            rate / 100,
            start,
            term,
            method,
            frequency
        )

    result = st.session_state.fixed_result

    if result:

        st.divider()

        st.subheader("Deposit Results")

        a, b, c, d = st.columns(4)

        with a:
            stat_card("PRINCIPAL", money(result["principal"]))

        with b:
            stat_card("INTEREST EARNED", money(result["interest"]), True)

        with c:
            stat_card("MATURITY VALUE", money(result["maturity_amount"]))

        with d:
            stat_card("TOTAL RECEIVED", money(result["total"]))

        st.success(
            "Maturity date: "
            + result["maturity"].strftime("%d/%m/%Y")
        )

        if result["method"] == "Monthly payout":

            st.info(
                "Interest is paid periodically. "
                "Principal is returned at maturity. "
                "Total periodic interest: "
                + money(result["paid"])
            )

        st.subheader("Asset Growth")

        svg_chart(
            [
                {
                    "name": "Balance",
                    "values": result["chart_values"],
                    "color": "#142B49"
                }
            ],
            "Fixed-term Growth",
            result["chart_labels"]
        )

        st.subheader("Detailed Interest Schedule")

        html_table(
            [
                "Period",
                "Start",
                "End",
                "Days",
                "Opening Balance",
                "Interest",
                "Paid",
                "Closing Balance"
            ],
            result["rows"]
        )

        st.divider()

        st.subheader("Early Withdrawal Simulator")

        a, b = st.columns(2)

        with a:

            withdrawal_date = st.date_input(
                "Withdrawal Date",
                value=min(
                    result["start"] + timedelta(days=30),
                    result["maturity"]
                ),
                min_value=result["start"],
                max_value=result["maturity"],
                key="wd"
            )

        with b:

            early_rate = st.number_input(
                "Early Withdrawal Rate (% / year)",
                min_value=0.0,
                max_value=100.0,
                value=0.1,
                step=0.05
            )

        days = (withdrawal_date - result["start"]).days

        early_interest = (
            result["principal"] * early_rate / 100 * days / 365
        )

        early_amount = result["principal"] + early_interest

        x, y, z = st.columns(3)

        x.metric("Days Held", days)
        y.metric("Interest", money(early_interest))
        z.metric("Withdrawal Amount", money(early_amount))

        st.warning(
            "Illustrative estimate only. Actual early withdrawal "
            "conditions depend on the bank's product agreement."
        )


# =========================================================
# 7. NON-TERM
# =========================================================

elif page == "Non-term Savings":

    st.title("Non-term Savings")

    st.caption("Flexible savings with daily interest accrual.")

    st.info(
        "Interest is calculated on daily balances using actual/365 "
        "and credited monthly in this simulation."
    )

    a, b = st.columns(2)

    with a:

        principal = st.number_input(
            "Initial Deposit (VND)",
            min_value=1000.0,
            value=50_000_000.0,
            step=1_000_000.0,
            key="np"
        )

        start = st.date_input(
            "Start Date",
            date.today(),
            key="ns"
        )

        rate = st.number_input(
            "Annual Interest Rate (%)",
            min_value=0.0,
            max_value=100.0,
            value=0.5,
            step=0.05,
            key="nr"
        )

        duration = st.number_input(
            "Duration (Months)",
            min_value=1,
            max_value=120,
            value=12,
            key="nd"
        )

    with b:

        st.markdown("""
        <div class="panel">
            <div class="panel-title">Account Characteristics</div>
            <p class="panel-text">
                • No fixed maturity date<br>
                • Flexible deposits<br>
                • Flexible withdrawals<br>
                • Daily interest accrual<br>
                • Variable interest rates<br>
                • Monthly interest capitalization
            </p>
        </div>
        """, unsafe_allow_html=True)

    st.divider()

    st.subheader("Transaction Management")

    with st.form("new_transaction"):

        tx_date = st.date_input(
            "Transaction Date",
            start,
            key="ntd"
        )

        tx_type = st.selectbox(
            "Transaction Type",
            ["Deposit", "Withdrawal"]
        )

        tx_amount = st.number_input(
            "Amount (VND)",
            min_value=1.0,
            value=1_000_000.0,
            step=100_000.0
        )

        add_tx = st.form_submit_button("Add Transaction")

        if add_tx:

            end = add_months(start, duration)

            if not start <= tx_date < end:

                st.error("Transaction date is outside the simulation period.")

            else:

                st.session_state.transactions.append({
                    "date": tx_date,
                    "type": tx_type,
                    "amount": tx_amount
                })

                st.success("Transaction added.")

    if st.session_state.transactions:

        tx_rows = [
            [
                x["date"].strftime("%d/%m/%Y"),
                x["type"],
                money(x["amount"])
            ]
            for x in st.session_state.transactions
        ]

        html_table(
            ["Date", "Type", "Amount"],
            tx_rows
        )

        if st.button("Clear Transactions"):
            st.session_state.transactions = []
            st.rerun()

    st.divider()

    st.subheader("Interest Rate Changes")

    with st.form("new_rate"):

        rate_date = st.date_input(
            "Effective Date",
            start + timedelta(days=30),
            key="nrd"
        )

        new_rate = st.number_input(
            "New Annual Rate (%)",
            min_value=0.0,
            max_value=100.0,
            value=0.75,
            step=0.05
        )

        add_rate = st.form_submit_button("Add Rate Change")

        if add_rate:

            end = add_months(start, duration)

            if not start <= rate_date < end:

                st.error("Rate change is outside the simulation period.")

            else:

                st.session_state.rate_changes.append({
                    "date": rate_date,
                    "rate": new_rate
                })

                st.success("Interest rate change added.")

    if st.session_state.rate_changes:

        html_table(
            ["Effective Date", "New Rate"],
            [
                [
                    x["date"].strftime("%d/%m/%Y"),
                    f"{x['rate']:.2f}%"
                ]
                for x in st.session_state.rate_changes
            ]
        )

        if st.button("Clear Rate Changes"):
            st.session_state.rate_changes = []
            st.rerun()

    st.divider()

    if st.button(
        "Calculate Non-term Savings",
        type="primary",
        use_container_width=True
    ):

        end = add_months(start, duration)

        valid_tx = all(
            start <= x["date"] < end
            for x in st.session_state.transactions
        )

        valid_rates = all(
            start <= x["date"] < end
            for x in st.session_state.rate_changes
        )

        if not valid_tx or not valid_rates:

            st.error("Please verify transaction and rate change dates.")

        else:

            try:

                st.session_state.flex_result = flexible_calculation(
                    principal,
                    rate / 100,
                    start,
                    duration,
                    st.session_state.transactions,
                    st.session_state.rate_changes
                )

            except ValueError as error:

                st.session_state.flex_result = None
                st.error(str(error))

    result = st.session_state.flex_result

    if result:

        st.divider()

        st.subheader("Non-term Results")

        a, b, c = st.columns(3)

        with a:
            stat_card("INITIAL PRINCIPAL", money(result["principal"]))

        with b:
            stat_card("INTEREST EARNED", money(result["interest"]), True)

        with c:
            stat_card("ENDING BALANCE", money(result["balance"]))

        st.success(
            "Simulation completed: "
            + result["end"].strftime("%d/%m/%Y")
        )

        st.subheader("Daily Balance Growth")

        svg_chart(
            [
                {
                    "name": "Balance",
                    "values": result["chart_values"],
                    "color": "#087F68"
                }
            ],
            "Non-term Savings Growth",
            result["chart_labels"]
        )

        st.subheader("Monthly Interest Summary")

        html_table(
            [
                "Month",
                "Deposits",
                "Withdrawals",
                "Interest",
                "Credited",
                "Closing Balance"
            ],
            result["monthly_rows"]
        )

        with st.expander("View Daily Ledger"):

            html_table(
                [
                    "Date",
                    "Opening",
                    "Deposits",
                    "Withdrawals",
                    "Interest",
                    "Credited",
                    "Closing",
                    "Rate"
                ],
                result["daily_rows"]
            )


# =========================================================
# 8. COMPARISON
# =========================================================

elif page == "Comparison":

    st.title("Savings Comparison")

    st.caption("Compare fixed-term and non-term savings.")

    a, b = st.columns(2)

    with a:

        principal = st.number_input(
            "Investment Amount",
            min_value=1000.0,
            value=100_000_000.0,
            step=1_000_000.0
        )

        months = st.selectbox(
            "Duration",
            [3, 6, 9, 12, 18, 24, 36],
            index=3,
            format_func=lambda x: f"{x} months"
        )

    with b:

        fixed_rate = st.number_input(
            "Fixed-term Rate (%)",
            value=5.5,
            min_value=0.0,
            max_value=100.0
        )

        flex_rate = st.number_input(
            "Non-term Rate (%)",
            value=0.5,
            min_value=0.0,
            max_value=100.0
        )

    if st.button("Compare Savings Products", type="primary"):

        fixed = fixed_calculation(
            principal,
            fixed_rate / 100,
            date.today(),
            months,
            "At maturity",
            12
        )

        flexible = flexible_calculation(
            principal,
            flex_rate / 100,
            date.today(),
            months,
            [],
            []
        )

        st.session_state.comparison = {
            "fixed": fixed,
            "flex": flexible
        }

    result = st.session_state.get("comparison")

    if result:

        fixed = result["fixed"]
        flex = result["flex"]

        html_table(
            ["Product", "Principal", "Interest", "Ending Balance"],
            [
                [
                    "Fixed-term",
                    money(principal),
                    money(fixed["interest"]),
                    money(fixed["total"])
                ],
                [
                    "Non-term",
                    money(principal),
                    money(flex["interest"]),
                    money(flex["balance"])
                ]
            ]
        )

        difference = fixed["total"] - flex["balance"]

        if difference > 0:

            st.success(
                "Fixed-term earns "
                + money(difference)
                + " more in this scenario."
            )

        elif difference < 0:

            st.info(
                "Non-term earns "
                + money(abs(difference))
                + " more in this scenario."
            )

        else:

            st.info("Both products have equal returns.")

    st.divider()

    st.subheader("Simple vs Compound Interest")

    p = st.number_input(
        "Principal",
        min_value=1000.0,
        value=100_000_000.0,
        key="cp"
    )

    r = st.number_input(
        "Annual Rate (%)",
        min_value=0.0,
        max_value=100.0,
        value=6.0,
        key="cr"
    )

    t = st.number_input(
        "Duration (Years)",
        min_value=0.1,
        value=5.0,
        key="ct"
    )

    n = st.selectbox(
        "Compounding Frequency",
        [12, 4, 2, 1]
    )

    simple = p * (1 + r / 100 * t)

    compound = p * (
        1 + (r / 100) / n
    ) ** (n * t)

    a, b, c = st.columns(3)

    a.metric("Simple Interest", money(simple - p))
    b.metric("Compound Interest", money(compound - p))
    c.metric("Difference", money(compound - simple))

    values_simple = []
    values_compound = []
    labels = []

    for month in range(int(t * 12) + 1):

        years = month / 12

        values_simple.append(
            p * (1 + r / 100 * years)
        )

        values_compound.append(
            p * (1 + r / 100 / n) ** (n * years)
        )

        labels.append(str(month))

    svg_chart(
        [
            {
                "name": "Simple",
                "values": values_simple,
                "color": "#142B49"
            },
            {
                "name": "Compound",
                "values": values_compound,
                "color": "#087F68"
            }
        ],
        "Simple vs Compound Growth",
        labels
    )


# =========================================================
# 9. SAVINGS GOAL
# =========================================================

elif page == "Savings Goal":

    st.title("Savings Goal")

    st.caption("Plan your future financial target.")

    a, b = st.columns(2)

    with a:

        target = st.number_input(
            "Target Savings",
            min_value=1000.0,
            value=200_000_000.0,
            step=1_000_000.0
        )

        current = st.number_input(
            "Current Savings",
            min_value=0.0,
            value=50_000_000.0,
            step=1_000_000.0
        )

    with b:

        monthly = st.number_input(
            "Monthly Contribution",
            min_value=0.0,
            value=5_000_000.0,
            step=500_000.0
        )

        annual = st.number_input(
            "Expected Annual Return (%)",
            min_value=0.0,
            max_value=100.0,
            value=5.0
        )

    balance = current
    month = 0

    monthly_rate = annual / 100 / 12

    values = [balance]
    labels = ["0"]

    while balance < target and month < 1200:

        balance = balance * (1 + monthly_rate) + monthly

        month += 1

        values.append(balance)
        labels.append(str(month))

        if monthly == 0 and monthly_rate == 0:
            break

    st.divider()

    if current >= target:

        st.success("Your target has already been reached.")

    elif balance >= target:

        a, b = st.columns(2)

        a.metric("Estimated Duration", f"{month} months")
        b.metric("Projected Savings", money(balance))

        progress = min(current / target, 1.0)

        st.progress(progress)

    else:

        st.warning("The target cannot be reached with these assumptions.")

    svg_chart(
        [
            {
                "name": "Savings",
                "values": values,
                "color": "#087F68"
            }
        ],
        "Savings Goal Projection",
        labels
    )


# =========================================================
# 10. REPORTS
# =========================================================

elif page == "Reports":

    st.title("Financial Reports")

    fixed = st.session_state.fixed_result
    flex = st.session_state.flex_result

    rows = []

    if fixed:

        rows.append([
            "Fixed-term",
            money(fixed["principal"]),
            money(fixed["interest"]),
            money(fixed["total"])
        ])

    if flex:

        rows.append([
            "Non-term",
            money(flex["principal"]),
            money(flex["interest"]),
            money(flex["balance"])
        ])

    if rows:

        html_table(
            ["Product", "Principal", "Interest", "Total"],
            rows
        )

        csv_rows = [
            "Product,Principal,Interest,Total"
        ]

        if fixed:

            csv_rows.append(
                "Fixed-term,"
                f"{fixed['principal']},"
                f"{fixed['interest']},"
                f"{fixed['total']}"
            )

        if flex:

            csv_rows.append(
                "Non-term,"
                f"{flex['principal']},"
                f"{flex['interest']},"
                f"{flex['balance']}"
            )

        csv_content = "\n".join(csv_rows)

        st.download_button(
            "Download Report CSV",
            data=csv_content,
            file_name="savora_report.csv",
            mime="text/csv"
        )

    else:

        st.info("Run a savings simulation to generate reports.")

    st.divider()

    st.subheader("Transaction History")

    if st.session_state.transactions:

        html_table(
            ["Date", "Type", "Amount"],
            [
                [
                    x["date"].strftime("%d/%m/%Y"),
                    x["type"],
                    money(x["amount"])
                ]
                for x in st.session_state.transactions
            ]
        )

    else:

        st.caption("No transaction history.")

    st.subheader("Interest Rate History")

    if st.session_state.rate_changes:

        html_table(
            ["Effective Date", "Interest Rate"],
            [
                [
                    x["date"].strftime("%d/%m/%Y"),
                    f"{x['rate']:.2f}%"
                ]
                for x in st.session_state.rate_changes
            ]
        )

    else:

        st.caption("No rate change history.")


# =========================================================
# 11. FOOTER
# =========================================================

st.divider()

st.markdown(
    """
    <div style="
        text-align:center;
        color:#58677C;
        padding:15px;
        font-size:13px;
    ">
        <b style="color:#142B49;">SAVORA.</b>
        Digital Savings Platform
        <br>
        Version 2.2 | Streamlit Only
        <br><br>
        Educational financial simulation.
        Not a real banking service.
    </div>
    """,
    unsafe_allow_html=True
)

st.markdown("""
<style>
/* MAIN BACKGROUND */
.stApp {
    background-color: #F1F5F9 !important;
    color: #172B4D !important;
}

/* ALL TEXT */
.stApp p,
.stApp label,
.stApp span,
.stApp div,
.stApp li {
    color: #172B4D;
}

/* SIDEBAR */
[data-testid="stSidebar"] {
    background-color: #102A43 !important;
}

[data-testid="stSidebar"] * {
    color: #FFFFFF !important;
}

[data-testid="stSidebar"] [data-testid="stMarkdownContainer"] p {
    color: #D9E5F0 !important;
}

/* HEADINGS */
h1, h2, h3, h4 {
    color: #102A43 !important;
    font-weight: 750 !important;
}

/* METRIC CARDS */
[data-testid="stMetric"] {
    background: #FFFFFF !important;
    border: 1px solid #D6E0EA !important;
    border-radius: 14px !important;
    padding: 18px !important;
}

[data-testid="stMetricLabel"] {
    color: #52657A !important;
}

[data-testid="stMetricValue"] {
    color: #102A43 !important;
    font-weight: 750 !important;
}

/* CUSTOM PANELS */
.panel {
    background: #FFFFFF !important;
    border: 1px solid #D6E0EA !important;
    border-radius: 16px !important;
    padding: 20px !important;
    color: #172B4D !important;
}

/* INPUTS */
.stTextInput input,
.stNumberInput input,
.stDateInput input,
.stSelectbox div[data-baseweb="select"] {
    background-color: #FFFFFF !important;
    color: #172B4D !important;
    border: 1px solid #A9B9CA !important;
    border-radius: 9px !important;
}

/* BUTTONS */
.stButton button,
.stDownloadButton button {
    background-color: #087F6A !important;
    color: #FFFFFF !important;
    border: none !important;
    border-radius: 9px !important;
    font-weight: 700 !important;
}

.stButton button:hover,
.stDownloadButton button:hover {
    background-color: #066653 !important;
    color: #FFFFFF !important;
}

/* TABLES */
[data-testid="stTable"],
[data-testid="stDataFrame"] {
    background-color: #FFFFFF !important;
}

[data-testid="stTable"] th {
    background-color: #102A43 !important;
    color: #FFFFFF !important;
}

[data-testid="stTable"] td {
    color: #172B4D !important;
}

/* LINKS */
a {
    color: #087F6A !important;
}

/* DIVIDERS */
hr {
    border-color: #D6E0EA !important;
}

/* ALERTS */
[data-testid="stAlert"] {
    border-radius: 12px !important;
}
</style>
""", unsafe_allow_html=True)
