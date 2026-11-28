
import streamlit as st
import pandas as pd
import plotly.graph_objects as go
from datetime import date, timedelta
import calendar
import math

# ============================================================
# SAVORA 2.0 | DIGITAL SAVINGS PLATFORM
# Python + Streamlit + Pandas + Plotly
# ============================================================

st.set_page_config(
    page_title="SAVORA | Digital Savings",
    page_icon="💎",
    layout="wide",
    initial_sidebar_state="expanded"
)

# ============================================================
# 1. DESIGN SYSTEM
# ============================================================

st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&display=swap');

html, body, [class*="css"] {
    font-family: 'Inter', sans-serif;
}

.stApp {
    background: #F5F7FA;
}

.block-container {
    max-width: 1450px;
    padding-top: 2rem;
    padding-bottom: 3rem;
}

[data-testid="stSidebar"] {
    background: #FFFFFF;
    border-right: 1px solid #E8EDF3;
}

[data-testid="stMetric"] {
    background: #FFFFFF;
    padding: 20px;
    border-radius: 14px;
    border: 1px solid #E8EDF3;
    box-shadow: 0 2px 8px rgba(16,29,50,0.03);
}

[data-testid="stMetricLabel"] {
    color: #64748B;
    font-size: 13px;
}

[data-testid="stMetricValue"] {
    color: #101D32;
    font-weight: 700;
}

div.stButton > button {
    border-radius: 9px;
    font-weight: 600;
    min-height: 42px;
}

h1, h2, h3 {
    color: #101D32;
    font-weight: 700;
}

div[data-testid="stExpander"] {
    background: white;
    border-radius: 12px;
    border: 1px solid #E8EDF3;
}

.savora-brand {
    font-size: 27px;
    font-weight: 800;
    color: #101D32;
    letter-spacing: 1px;
}

.savora-subtitle {
    color: #64748B;
    font-size: 12px;
    letter-spacing: 2px;
}

.hero {
    background: linear-gradient(120deg, #101D32, #1D3557);
    padding: 28px;
    border-radius: 18px;
    color: white;
    margin-bottom: 22px;
}

.hero h2 {
    color: white;
    margin-bottom: 5px;
}

.hero p {
    color: #CBD5E1;
}

.section-caption {
    color: #64748B;
    font-size: 13px;
}

</style>
""", unsafe_allow_html=True)


# ============================================================
# 2. CONSTANTS AND SESSION STATE
# ============================================================

CURRENCY = "VND"

FIXED_RATE_TABLE = {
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

if "savings_goal" not in st.session_state:
    st.session_state.savings_goal = 200_000_000


# ============================================================
# 3. HELPER FUNCTIONS
# ============================================================

def money(value):
    return f"{value:,.0f} VND"


def add_months(original_date, months):
    """Add calendar months while preserving valid calendar dates."""
    month_index = original_date.month - 1 + months
    year = original_date.year + month_index // 12
    month = month_index % 12 + 1

    day = min(
        original_date.day,
        calendar.monthrange(year, month)[1]
    )

    return date(year, month, day)


def make_chart(data, x, series, title, y_title="Amount (VND)"):
    fig = go.Figure()

    colors = ["#1D3557", "#16A085", "#E6A23C"]

    for i, (column, label) in enumerate(series):
        fig.add_trace(
            go.Scatter(
                x=data[x],
                y=data[column],
                mode="lines+markers",
                name=label,
                line=dict(
                    color=colors[i % len(colors)],
                    width=3
                ),
                marker=dict(size=5)
            )
        )

    fig.update_layout(
        title=title,
        xaxis_title=x,
        yaxis_title=y_title,
        template="plotly_white",
        height=390,
        hovermode="x unified",
        margin=dict(l=20, r=20, t=60, b=20),
        legend=dict(
            orientation="h",
            y=1.12
        )
    )

    fig.update_yaxes(tickformat=",.0f")

    return fig


def calculate_fixed(
    principal,
    annual_rate,
    start_date,
    months,
    payout_method,
    frequency=12
):
    """
    Fixed-term savings calculation.

    At maturity:
        Simple interest, paid at maturity.

    Monthly payout:
        Simple interest paid periodically.

    Reinvest:
        Interest is capitalized at each selected period.

    This is an illustrative model using actual calendar days / 365.
    """

    maturity_date = add_months(start_date, months)

    interval_months = 12 // frequency

    rows = []
    current_date = start_date
    balance = principal
    total_interest = 0
    total_paid_out = 0
    period = 0

    while current_date < maturity_date:

        next_date = min(
            add_months(current_date, interval_months),
            maturity_date
        )

        days = (next_date - current_date).days

        if payout_method == "Reinvest interest":
            interest = (
                balance
                * ((1 + annual_rate / frequency) ** (
                    days / (365 / frequency)
                ) - 1)
            )
        else:
            interest = principal * annual_rate * days / 365

        opening_balance = balance

        if payout_method == "Reinvest interest":
            balance += interest

        elif payout_method == "Monthly payout":
            total_paid_out += interest

        total_interest += interest
        period += 1

        rows.append({
            "Period": period,
            "From": current_date,
            "To": next_date,
            "Days": days,
            "Opening Balance": opening_balance,
            "Interest Earned": interest,
            "Interest Paid Out": (
                interest if payout_method == "Monthly payout" else 0
            ),
            "Closing Balance": balance
        })

        current_date = next_date

    if payout_method == "Reinvest interest":
        maturity_amount = balance
        total_received = balance

    elif payout_method == "Monthly payout":
        maturity_amount = principal
        total_received = principal + total_paid_out

    else:
        maturity_amount = principal + total_interest
        total_received = maturity_amount

    return {
        "maturity_date": maturity_date,
        "maturity_amount": maturity_amount,
        "total_interest": total_interest,
        "total_received": total_received,
        "total_paid_out": total_paid_out,
        "schedule": pd.DataFrame(rows)
    }


def calculate_early_withdrawal(
    principal,
    penalty_rate,
    start_date,
    withdrawal_date
):
    """Illustrative early-withdrawal calculation."""
    days = (withdrawal_date - start_date).days

    if days < 0:
        raise ValueError("Withdrawal date cannot precede deposit date.")

    interest = principal * penalty_rate * days / 365

    return {
        "days": days,
        "interest": interest,
        "total": principal + interest
    }


def calculate_flexible(
    principal,
    annual_rate,
    start_date,
    months,
    transactions,
    rate_changes
):
    """
    Non-term savings simulation.

    - Daily interest accrual.
    - Monthly interest capitalization.
    - Deposits and withdrawals affect the daily balance.
    - Rate changes apply from their effective date.
    - Uses actual calendar days / 365.

    Transactions are assumed to occur at the beginning of the day.
    """

    end_date = add_months(start_date, months)

    tx_by_date = {}
    for tx in transactions:
        tx_by_date.setdefault(tx["Date"], []).append(tx)

    rates_by_date = {}
    for change in rate_changes:
        rates_by_date[change["Date"]] = change["Rate"] / 100

    balance = principal
    current_rate = annual_rate

    accrued_interest = 0
    total_interest = 0

    daily_rows = []
    monthly_data = {}

    current_date = start_date

    while current_date < end_date:

        if current_date in rates_by_date:
            current_rate = rates_by_date[current_date]

        opening_balance = balance

        daily_deposits = 0
        daily_withdrawals = 0

        # Apply transactions at the beginning of the day.
        for tx in tx_by_date.get(current_date, []):

            amount = float(tx["Amount"])

            if tx["Type"] == "Deposit":
                balance += amount
                daily_deposits += amount

            elif tx["Type"] == "Withdrawal":
                if amount > balance:
                    raise ValueError(
                        f"Withdrawal on {current_date} exceeds "
                        "the available balance."
                    )

                balance -= amount
                daily_withdrawals += amount

        interest_today = balance * current_rate / 365

        accrued_interest += interest_today
        total_interest += interest_today

        balance_before_credit = balance

        # Capitalize interest at month-end or simulation end.
        is_month_end = (
            current_date.day == calendar.monthrange(
                current_date.year,
                current_date.month
            )[1]
        )

        is_final_day = current_date == end_date - timedelta(days=1)

        credited_today = 0

        if is_month_end or is_final_day:
            credited_today = accrued_interest
            balance += accrued_interest
            accrued_interest = 0

        month_key = current_date.strftime("%Y-%m")

        if month_key not in monthly_data:
            monthly_data[month_key] = {
                "Month": month_key,
                "Deposits": 0,
                "Withdrawals": 0,
                "Interest Earned": 0,
                "Interest Credited": 0,
                "Closing Balance": balance
            }

        monthly_data[month_key]["Deposits"] += daily_deposits
        monthly_data[month_key]["Withdrawals"] += daily_withdrawals
        monthly_data[month_key]["Interest Earned"] += interest_today
        monthly_data[month_key]["Interest Credited"] += credited_today
        monthly_data[month_key]["Closing Balance"] = balance

        daily_rows.append({
            "Date": current_date,
            "Opening Balance": opening_balance,
            "Deposits": daily_deposits,
            "Withdrawals": daily_withdrawals,
            "Interest Earned": interest_today,
            "Interest Credited": credited_today,
            "Closing Balance": balance,
            "Annual Rate (%)": current_rate * 100
        })

        current_date += timedelta(days=1)

    return {
        "end_date": end_date,
        "ending_balance": balance,
        "total_interest": total_interest,
        "monthly": pd.DataFrame(list(monthly_data.values())),
        "daily": pd.DataFrame(daily_rows)
    }


# ============================================================
# 4. SIDEBAR NAVIGATION
# ============================================================

with st.sidebar:

    st.markdown(
        '<div class="savora-brand">SAVORA.</div>',
        unsafe_allow_html=True
    )

    st.markdown(
        '<div class="savora-subtitle">DIGITAL SAVINGS PLATFORM</div>',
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
        ],
        label_visibility="visible"
    )

    st.divider()

    st.markdown("**ACCOUNT OVERVIEW**")
    st.caption("Demo Mode")
    st.caption("Currency: VND")

    st.divider()

    st.caption("SAVORA 2.0")
    st.caption("Digital Savings Management")


# ============================================================
# 5. DASHBOARD
# ============================================================

if page == "Dashboard":

    st.markdown("""
    <div class="hero">
        <h2>Welcome to SAVORA</h2>
        <p>Your savings. Your future. Your financial control.</p>
    </div>
    """, unsafe_allow_html=True)

    fixed = st.session_state.fixed_result
    flexible = st.session_state.flex_result

    fixed_balance = (
        fixed["total_received"] if fixed else 0
    )

    flex_balance = (
        flexible["ending_balance"] if flexible else 0
    )

    total_balance = fixed_balance + flex_balance

    fixed_interest = fixed["total_interest"] if fixed else 0
    flex_interest = flexible["total_interest"] if flexible else 0

    total_interest = fixed_interest + flex_interest

    st.subheader("Financial Overview")

    c1, c2, c3, c4 = st.columns(4)

    c1.metric(
        "Total Savings",
        money(total_balance)
    )

    c2.metric(
        "Total Interest Earned",
        money(total_interest)
    )

    c3.metric(
        "Fixed-term Savings",
        money(fixed_balance)
    )

    c4.metric(
        "Non-term Savings",
        money(flex_balance)
    )

    st.caption(
        "Dashboard totals use the latest simulations from each savings module. "
        "They are not connected to real bank accounts."
    )

    st.divider()

    st.subheader("Savings Portfolio")

    portfolio = pd.DataFrame({
        "Product": [
            "Fixed-term Savings",
            "Non-term Savings"
        ],
        "Balance": [
            fixed_balance,
            flex_balance
        ]
    })

    if total_balance > 0:

        fig = go.Figure(
            data=[
                go.Pie(
                    labels=portfolio["Product"],
                    values=portfolio["Balance"],
                    hole=0.65,
                    marker=dict(
                        colors=["#1D3557", "#16A085"]
                    ),
                    textinfo="label+percent"
                )
            ]
        )

        fig.update_layout(
            height=380,
            template="plotly_white",
            margin=dict(t=30, b=20)
        )

        st.plotly_chart(fig, use_container_width=True)

    else:
        st.info(
            "No savings simulations yet. Start by creating "
            "a Fixed-term or Non-term savings simulation."
        )

    st.divider()

    st.subheader("Quick Access")

    q1, q2 = st.columns(2)

    with q1:
        st.markdown("### 🔒 Fixed-term")
        st.write("Lock your deposit for a selected period and earn a fixed rate.")
        st.caption("Predictable returns and maturity date.")

    with q2:
        st.markdown("### 💧 Non-term")
        st.write("Manage flexible deposits and withdrawals.")
        st.caption("Daily interest based on eligible balances.")


# ============================================================
# 6. FIXED-TERM SAVINGS
# ============================================================

elif page == "Fixed-term Savings":

    st.title("🔒 Fixed-term Savings")

    st.caption(
        "Earn a predetermined interest rate over a defined deposit term."
    )

    st.info(
        "Demo interest rates are illustrative only. "
        "They are not current bank quotations."
    )

    left, right = st.columns([1, 1.5])

    with left:

        st.subheader("Deposit Configuration")

        fixed_principal = st.number_input(
            "Deposit Amount (VND)",
            min_value=1000.0,
            value=100_000_000.0,
            step=1_000_000.0,
            key="fixed_principal"
        )

        start_date = st.date_input(
            "Start Date",
            value=date.today(),
            key="fixed_start"
        )

        selected_term = st.selectbox(
            "Deposit Term",
            list(FIXED_RATE_TABLE.keys()),
            format_func=lambda x: f"{x} months",
            key="fixed_term"
        )

        suggested_rate = FIXED_RATE_TABLE[selected_term]

        fixed_rate = st.number_input(
            "Fixed Interest Rate (% per year)",
            min_value=0.0,
            max_value=100.0,
            value=float(suggested_rate),
            step=0.1,
            key="fixed_rate"
        )

        payout_method = st.selectbox(
            "Interest Payment Method",
            [
                "At maturity",
                "Monthly payout",
                "Reinvest interest"
            ]
        )

        compounding_frequency = st.selectbox(
            "Compounding Frequency",
            [
                12,
                4,
                2,
                1
            ],
            format_func=lambda x: {
                12: "Monthly",
                4: "Quarterly",
                2: "Semi-annually",
                1: "Annually"
            }[x],
            disabled=(payout_method != "Reinvest interest")
        )

        calculate_fixed_button = st.button(
            "Calculate Fixed-term Savings",
            type="primary",
            use_container_width=True
        )

    with right:

        st.subheader("Available Interest Rates")

        rate_table = pd.DataFrame([
            {
                "Term": f"{term} months",
                "Annual Rate": f"{rate:.2f}%"
            }
            for term, rate in FIXED_RATE_TABLE.items()
        ])

        st.dataframe(
            rate_table,
            hide_index=True,
            use_container_width=True
        )

        st.markdown("#### Product Features")

        st.markdown("""
        - Predetermined interest rate
        - Defined maturity date
        - Interest paid at maturity or periodically
        - Optional reinvestment simulation
        - Early withdrawal simulation
        """)

    if calculate_fixed_button:

        result = calculate_fixed(
            fixed_principal,
            fixed_rate / 100,
            start_date,
            selected_term,
            payout_method,
            compounding_frequency
        )

        st.session_state.fixed_result = result

        st.session_state.fixed_result["principal"] = fixed_principal
        st.session_state.fixed_result["rate"] = fixed_rate
        st.session_state.fixed_result["term"] = selected_term
        st.session_state.fixed_result["start_date"] = start_date
        st.session_state.fixed_result["payout_method"] = payout_method

    result = st.session_state.fixed_result

    if result:

        st.divider()

        st.subheader("Fixed-term Results")

        a, b, c, d = st.columns(4)

        a.metric(
            "Principal",
            money(result["principal"])
        )

        b.metric(
            "Interest Earned",
            money(result["total_interest"])
        )

        c.metric(
            "Maturity Value",
            money(result["maturity_amount"])
        )

        d.metric(
            "Total Cash Received",
            money(result["total_received"])
        )

        st.success(
            f"Maturity date: {result['maturity_date'].strftime('%d/%m/%Y')}"
        )

        if payout_method == "Monthly payout":
            st.info(
                f"Total interest paid during the term: "
                f"{money(result['total_paid_out'])}. "
                "Principal is returned at maturity."
            )

        st.subheader("Fixed-term Growth")

        schedule = result["schedule"]

        fig = go.Figure()

        fig.add_trace(
            go.Scatter(
                x=schedule["To"],
                y=schedule["Closing Balance"],
                mode="lines+markers",
                name="Deposit Balance",
                line=dict(color="#1D3557", width=3)
            )
        )

        fig.update_layout(
            template="plotly_white",
            height=380,
            xaxis_title="Date",
            yaxis_title="Balance (VND)",
            hovermode="x unified"
        )

        fig.update_yaxes(tickformat=",.0f")

        st.plotly_chart(fig, use_container_width=True)

        st.subheader("Interest Schedule")

        st.dataframe(
            schedule.style.format({
                "Opening Balance": "{:,.0f}",
                "Interest Earned": "{:,.0f}",
                "Interest Paid Out": "{:,.0f}",
                "Closing Balance": "{:,.0f}"
            }),
            use_container_width=True,
            hide_index=True
        )

        # Early withdrawal
        st.divider()

        st.subheader("Early Withdrawal Simulator")

        st.caption(
            "Illustrative simulation using a configurable early-withdrawal rate."
        )

        e1, e2 = st.columns(2)

        with e1:

            withdrawal_date = st.date_input(
                "Proposed Withdrawal Date",
                value=min(
                    date.today() + timedelta(days=30),
                    result["maturity_date"]
                ),
                min_value=result["start_date"],
                max_value=result["maturity_date"],
                key="withdrawal_date"
            )

        with e2:

            penalty_rate = st.number_input(
                "Early Withdrawal Interest Rate (% per year)",
                min_value=0.0,
                max_value=100.0,
                value=0.1,
                step=0.05
            )

        early = calculate_early_withdrawal(
            result["principal"],
            penalty_rate / 100,
            result["start_date"],
            withdrawal_date
        )

        e1, e2, e3 = st.columns(3)

        e1.metric(
            "Days Held",
            f"{early['days']} days"
        )

        e2.metric(
            "Early Withdrawal Interest",
            money(early["interest"])
        )

        e3.metric(
            "Early Withdrawal Amount",
            money(early["total"])
        )

        st.warning(
            "This is a simplified early-withdrawal model. "
            "Actual banks may apply different rules, including "
            "partial withdrawal, loss of preferential interest, "
            "or product-specific conditions."
        )


# ============================================================
# 7. NON-TERM SAVINGS
# ============================================================

elif page == "Non-term Savings":

    st.title("💧 Non-term Savings")

    st.caption(
        "Flexible savings with daily interest accrual and "
        "balance-based calculations."
    )

    st.info(
        "The model calculates interest daily using actual daily balances "
        "and capitalizes accrued interest monthly."
    )

    left, right = st.columns([1, 1.5])

    with left:

        st.subheader("Account Configuration")

        flex_principal = st.number_input(
            "Initial Deposit (VND)",
            min_value=1000.0,
            value=50_000_000.0,
            step=1_000_000.0,
            key="flex_principal"
        )

        flex_start = st.date_input(
            "Start Date",
            value=date.today(),
            key="flex_start"
        )

        flex_rate = st.number_input(
            "Initial Annual Interest Rate (%)",
            min_value=0.0,
            max_value=100.0,
            value=0.5,
            step=0.05
        )

        flex_duration = st.number_input(
            "Simulation Duration (Months)",
            min_value=1,
            max_value=120,
            value=12,
            step=1
        )

    with right:

        st.subheader("Account Information")

        st.markdown("""
        **Non-term Savings Characteristics**

        - No predetermined maturity date
        - Flexible deposits and withdrawals
        - Interest accrues on daily eligible balance
        - Interest rate can change
        - Monthly interest capitalization in this model
        """)

        st.metric(
            "Initial Deposit",
            money(flex_principal)
        )

        st.metric(
            "Initial Interest Rate",
            f"{flex_rate:.2f}% / year"
        )

    st.divider()

    # Transaction manager

    st.subheader("Transaction Management")

    with st.form("transaction_form"):

        tx_date = st.date_input(
            "Transaction Date",
            value=flex_start,
            key="new_tx_date"
        )

        tx_type = st.selectbox(
            "Transaction Type",
            ["Deposit", "Withdrawal"]
        )

        tx_amount = st.number_input(
            "Transaction Amount (VND)",
            min_value=0.0,
            value=1_000_000.0,
            step=100_000.0
        )

        add_tx = st.form_submit_button(
            "Add Transaction",
            use_container_width=True
        )

        if add_tx:

            if tx_amount <= 0:
                st.error("Transaction amount must be positive.")

            else:
                st.session_state.transactions.append({
                    "Date": tx_date,
                    "Type": tx_type,
                    "Amount": tx_amount
                })

                st.success("Transaction added.")

    if st.session_state.transactions:

        tx_df = pd.DataFrame(
            st.session_state.transactions
        )

        st.dataframe(
            tx_df,
            hide_index=True,
            use_container_width=True
        )

        if st.button("Clear All Transactions"):
            st.session_state.transactions = []
            st.rerun()

    else:
        st.caption("No additional transactions added.")

    st.divider()

    # Interest rate change manager

    st.subheader("Interest Rate Changes")

    with st.form("rate_change_form"):

        rate_date = st.date_input(
            "Effective Date",
            value=flex_start + timedelta(days=30),
            key="new_rate_date"
        )

        new_rate = st.number_input(
            "New Annual Interest Rate (%)",
            min_value=0.0,
            max_value=100.0,
            value=0.75,
            step=0.05
        )

        add_rate = st.form_submit_button(
            "Add Rate Change",
            use_container_width=True
        )

        if add_rate:

            st.session_state.rate_changes.append({
                "Date": rate_date,
                "Rate": new_rate
            })

            st.success("Interest rate change added.")

    if st.session_state.rate_changes:

        rate_df = pd.DataFrame(
            st.session_state.rate_changes
        )

        st.dataframe(
            rate_df,
            hide_index=True,
            use_container_width=True
        )

        if st.button("Clear All Rate Changes"):
            st.session_state.rate_changes = []
            st.rerun()

    else:
        st.caption("No rate changes scheduled.")

    # Calculate button

    st.divider()

    if st.button(
        "Calculate Non-term Savings",
        type="primary",
        use_container_width=True
    ):

        end_date = add_months(
            flex_start,
            flex_duration
        )

        valid_transactions = all(
            flex_start <= tx["Date"] < end_date
            for tx in st.session_state.transactions
        )

        valid_rates = all(
            flex_start <= change["Date"] < end_date
            for change in st.session_state.rate_changes
        )

        if not valid_transactions:
            st.error(
                "All transaction dates must fall within "
                "the simulation period."
            )

        elif not valid_rates:
            st.error(
                "All interest rate changes must fall within "
                "the simulation period."
            )

        else:

            try:

                result = calculate_flexible(
                    flex_principal,
                    flex_rate / 100,
                    flex_start,
                    flex_duration,
                    st.session_state.transactions,
                    st.session_state.rate_changes
                )

                st.session_state.flex_result = result

                st.session_state.flex_result["principal"] = flex_principal
                st.session_state.flex_result["rate"] = flex_rate
                st.session_state.flex_result["duration"] = flex_duration
                st.session_state.flex_result["start_date"] = flex_start

            except ValueError as error:
                st.error(str(error))

    result = st.session_state.flex_result

    if result:

        st.divider()

        st.subheader("Non-term Savings Results")

        a, b, c = st.columns(3)

        a.metric(
            "Initial Deposit",
            money(result["principal"])
        )

        b.metric(
            "Total Interest Earned",
            money(result["total_interest"])
        )

        c.metric(
            "Ending Balance",
            money(result["ending_balance"])
        )

        st.success(
            f"Simulation completed. End date: "
            f"{result['end_date'].strftime('%d/%m/%Y')}"
        )

        st.subheader("Balance Growth")

        daily_df = result["daily"]

        fig = go.Figure()

        fig.add_trace(
            go.Scatter(
                x=daily_df["Date"],
                y=daily_df["Closing Balance"],
                mode="lines",
                name="Account Balance",
                line=dict(
                    color="#16A085",
                    width=2.5
                ),
                fill="tozeroy",
                fillcolor="rgba(22,160,133,0.08)"
            )
        )

        fig.update_layout(
            template="plotly_white",
            height=400,
            hovermode="x unified",
            xaxis_title="Date",
            yaxis_title="Balance (VND)"
        )

        fig.update_yaxes(tickformat=",.0f")

        st.plotly_chart(fig, use_container_width=True)

        st.subheader("Monthly Interest Summary")

        monthly_df = result["monthly"]

        st.dataframe(
            monthly_df.style.format({
                "Deposits": "{:,.0f}",
                "Withdrawals": "{:,.0f}",
                "Interest Earned": "{:,.0f}",
                "Interest Credited": "{:,.0f}",
                "Closing Balance": "{:,.0f}"
            }),
            use_container_width=True,
            hide_index=True
        )

        with st.expander("View daily transaction and interest ledger"):

            st.dataframe(
                daily_df.style.format({
                    "Opening Balance": "{:,.0f}",
                    "Deposits": "{:,.0f}",
                    "Withdrawals": "{:,.0f}",
                    "Interest Earned": "{:,.2f}",
                    "Interest Credited": "{:,.2f}",
                    "Closing Balance": "{:,.2f}",
                    "Annual Rate (%)": "{:.2f}%"
                }),
                use_container_width=True,
                hide_index=True
            )


# ============================================================
# 8. COMPARISON & WHAT-IF SIMULATION
# ============================================================

elif page == "Comparison":

    st.title("⚖️ Savings Comparison")

    st.caption(
        "Compare savings strategies and simulate alternative scenarios."
    )

    st.subheader("What-if Simulation")

    c1, c2 = st.columns(2)

    with c1:

        compare_principal = st.number_input(
            "Investment Amount (VND)",
            min_value=1000.0,
            value=100_000_000.0,
            step=1_000_000.0
        )

        compare_months = st.selectbox(
            "Investment Duration",
            [3, 6, 9, 12, 18, 24, 36],
            index=3,
            format_func=lambda x: f"{x} months"
        )

    with c2:

        compare_fixed_rate = st.number_input(
            "Fixed-term Interest Rate (%)",
            min_value=0.0,
            max_value=100.0,
            value=5.5,
            step=0.1
        )

        compare_flex_rate = st.number_input(
            "Non-term Interest Rate (%)",
            min_value=0.0,
            max_value=100.0,
            value=0.5,
            step=0.05
        )

    comparison_frequency = st.selectbox(
        "Fixed-term Reinvestment Frequency",
        [12, 4, 2, 1],
        format_func=lambda x: {
            12: "Monthly",
            4: "Quarterly",
            2: "Semi-annually",
            1: "Annually"
        }[x]
    )

    if st.button(
        "Run Comparison",
        type="primary",
        use_container_width=True
    ):

        fixed = calculate_fixed(
            compare_principal,
            compare_fixed_rate / 100,
            date.today(),
            compare_months,
            "At maturity",
            comparison_frequency
        )

        flexible = calculate_flexible(
            compare_principal,
            compare_flex_rate / 100,
            date.today(),
            compare_months,
            [],
            []
        )

        comparison_df = pd.DataFrame({
            "Product": [
                "Fixed-term Savings",
                "Non-term Savings"
            ],
            "Principal": [
                compare_principal,
                compare_principal
            ],
            "Interest Earned": [
                fixed["total_interest"],
                flexible["total_interest"]
            ],
            "Ending Balance": [
                fixed["total_received"],
                flexible["ending_balance"]
            ]
        })

        st.session_state.comparison_result = comparison_df

    if "comparison_result" in st.session_state:

        comparison_df = st.session_state.comparison_result

        st.divider()

        st.subheader("Comparison Results")

        st.dataframe(
            comparison_df.style.format({
                "Principal": "{:,.0f}",
                "Interest Earned": "{:,.0f}",
                "Ending Balance": "{:,.0f}"
            }),
            use_container_width=True,
            hide_index=True
        )

        fig = go.Figure()

        fig.add_trace(
            go.Bar(
                x=comparison_df["Product"],
                y=comparison_df["Ending Balance"],
                marker_color=["#1D3557", "#16A085"],
                text=[
                    f"{x:,.0f}"
                    for x in comparison_df["Ending Balance"]
                ],
                textposition="outside"
            )
        )

        fig.update_layout(
            title="Ending Balance Comparison",
            template="plotly_white",
            height=400,
            yaxis_title="VND"
        )

        st.plotly_chart(fig, use_container_width=True)

        difference = (
            comparison_df.iloc[0]["Ending Balance"]
            - comparison_df.iloc[1]["Ending Balance"]
        )

        if difference > 0:
            st.success(
                f"Fixed-term generates {money(difference)} "
                "more in this scenario."
            )
        elif difference < 0:
            st.info(
                f"Non-term generates {money(abs(difference))} "
                "more in this scenario."
            )
        else:
            st.info("Both products generate the same ending balance.")

    st.divider()

    st.subheader("Interest Rate Sensitivity")

    sensitivity_rate = st.slider(
        "Change the fixed-term interest rate",
        min_value=0.0,
        max_value=15.0,
        value=5.5,
        step=0.25
    )

    sensitivity_amount = 100_000_000
    sensitivity_months = 12

    sensitivity_values = []

    for rate in [
        sensitivity_rate - 1,
        sensitivity_rate - 0.5,
        sensitivity_rate,
        sensitivity_rate + 0.5,
        sensitivity_rate + 1
    ]:

        rate = max(0, rate)

        outcome = calculate_fixed(
            sensitivity_amount,
            rate / 100,
            date.today(),
            sensitivity_months,
            "At maturity",
            12
        )

        sensitivity_values.append({
            "Interest Rate": rate,
            "Total Received": outcome["total_received"]
        })

    sensitivity_df = pd.DataFrame(sensitivity_values)

    st.dataframe(
        sensitivity_df.style.format({
            "Interest Rate": "{:.2f}%",
            "Total Received": "{:,.0f}"
        }),
        use_container_width=True,
        hide_index=True
    )


# ============================================================
# 9. SAVINGS GOAL
# ============================================================

elif page == "Savings Goal":

    st.title("🎯 Savings Goal")

    st.caption(
        "Plan your future savings and estimate how much you need to save."
    )

    c1, c2 = st.columns(2)

    with c1:

        goal = st.number_input(
            "Target Savings Amount (VND)",
            min_value=1000.0,
            value=float(st.session_state.savings_goal),
            step=1_000_000.0
        )

        current_savings = st.number_input(
            "Current Savings (VND)",
            min_value=0.0,
            value=50_000_000.0,
            step=1_000_000.0
        )

    with c2:

        monthly_contribution = st.number_input(
            "Monthly Contribution (VND)",
            min_value=0.0,
            value=5_000_000.0,
            step=500_000.0
        )

        expected_rate = st.number_input(
            "Expected Annual Return (%)",
            min_value=0.0,
            max_value=100.0,
            value=5.0,
            step=0.1
        )

    st.session_state.savings_goal = goal

    monthly_rate = expected_rate / 100 / 12

    balance = current_savings
    months_needed = 0

    goal_history = [{
        "Month": 0,
        "Savings": balance
    }]

    while balance < goal and months_needed < 1200:

        balance = (
            balance * (1 + monthly_rate)
            + monthly_contribution
        )

        months_needed += 1

        goal_history.append({
            "Month": months_needed,
            "Savings": balance
        })

        if monthly_contribution == 0 and monthly_rate == 0:
            break

    st.divider()

    if current_savings >= goal:

        st.success("Congratulations! Your savings goal has been reached.")

    elif balance >= goal:

        a, b = st.columns(2)

        a.metric(
            "Estimated Time to Goal",
            f"{months_needed} months"
        )

        b.metric(
            "Estimated Savings",
            money(balance)
        )

        st.info(
            f"Approximately {months_needed // 12} years "
            f"and {months_needed % 12} months to reach your goal."
        )

    else:

        st.warning(
            "The target cannot be reached with the current "
            "contribution and interest assumptions."
        )

    goal_df = pd.DataFrame(goal_history)

    fig = go.Figure()

    fig.add_trace(
        go.Scatter(
            x=goal_df["Month"],
            y=goal_df["Savings"],
            mode="lines",
            fill="tozeroy",
            name="Projected Savings",
            line=dict(
                color="#16A085",
                width=3
            )
        )
    )

    fig.add_hline(
        y=goal,
        line_dash="dash",
        line_color="#E6A23C",
        annotation_text="Target"
    )

    fig.update_layout(
        title="Savings Goal Projection",
        template="plotly_white",
        height=400,
        xaxis_title="Months",
        yaxis_title="Savings (VND)"
    )

    fig.update_yaxes(tickformat=",.0f")

    st.plotly_chart(fig, use_container_width=True)

    st.caption(
        "Projection assumes contributions at the end of each month "
        "and a constant monthly-equivalent interest rate."
    )


# ============================================================
# 10. REPORTS
# ============================================================

elif page == "Reports":

    st.title("📑 Financial Reports")

    st.caption(
        "Review and export the latest savings simulations."
    )

    fixed = st.session_state.fixed_result
    flexible = st.session_state.flex_result

    report_rows = []

    if fixed:

        report_rows.append({
            "Product": "Fixed-term Savings",
            "Principal": fixed["principal"],
            "Interest Earned": fixed["total_interest"],
            "Total Received": fixed["total_received"],
            "Interest Rate (%)": fixed["rate"],
            "Term": f"{fixed['term']} months"
        })

    if flexible:

        report_rows.append({
            "Product": "Non-term Savings",
            "Principal": flexible["principal"],
            "Interest Earned": flexible["total_interest"],
            "Total Received": flexible["ending_balance"],
            "Interest Rate (%)": flexible["rate"],
            "Term": f"{flexible['duration']} months"
        })

    if report_rows:

        report_df = pd.DataFrame(report_rows)

        st.dataframe(
            report_df.style.format({
                "Principal": "{:,.0f}",
                "Interest Earned": "{:,.0f}",
                "Total Received": "{:,.0f}",
                "Interest Rate (%)": "{:.2f}%"
            }),
            use_container_width=True,
            hide_index=True
        )

        csv = report_df.to_csv(
            index=False
        ).encode("utf-8-sig")

        st.download_button(
            "Download Savings Report (CSV)",
            data=csv,
            file_name="savora_savings_report.csv",
            mime="text/csv"
        )

    else:

        st.info(
            "No reports available. Complete a savings simulation first."
        )

    st.divider()

    st.subheader("Transaction History")

    if st.session_state.transactions:

        tx_report = pd.DataFrame(
            st.session_state.transactions
        )

        st.dataframe(
            tx_report,
            hide_index=True,
            use_container_width=True
        )

    else:
        st.caption("No non-term transactions recorded.")

    st.subheader("Interest Rate History")

    if st.session_state.rate_changes:

        rate_report = pd.DataFrame(
            st.session_state.rate_changes
        )

        st.dataframe(
            rate_report,
            hide_index=True,
            use_container_width=True
        )

    else:
        st.caption("No interest rate changes recorded.")


# ============================================================
# 11. FOOTER
# ============================================================

st.divider()

footer1, footer2 = st.columns(2)

with footer1:

    st.markdown(
        "**SAVORA.** | Digital Savings Platform"
    )

    st.caption(
        "Smart savings management and financial simulation."
    )

with footer2:

    st.caption(
        "Version 2.0 | Python + Streamlit + Pandas + Plotly"
    )

    st.caption(
        "Educational simulation only. Not a banking or deposit-taking service."
    )
