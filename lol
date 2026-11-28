
import math
import pandas as pd
import plotly.graph_objects as go
import streamlit as st

# =====================================================
# FINTECH INTEREST CALCULATOR
# =====================================================

st.set_page_config(
    page_title="FinTech Interest Calculator",
    page_icon="💰",
    layout="wide"
)

# ------------------- STYLING -------------------------

st.markdown("""
<style>
    .block-container {
        padding-top: 2rem;
        padding-bottom: 2rem;
    }

    h1, h2, h3 {
        font-family: Arial, sans-serif;
    }

    [data-testid="stMetric"] {
        background-color: rgba(128, 128, 128, 0.08);
        padding: 18px;
        border-radius: 12px;
        border: 1px solid rgba(128, 128, 128, 0.15);
    }
</style>
""", unsafe_allow_html=True)


# ------------------ FUNCTIONS ------------------------

def format_money(value):
    return f"{value:,.2f} VND"


def calculate_interest(
    principal,
    annual_rate,
    years,
    frequency,
    interest_type
):
    """
    Calculate simple or compound interest.

    principal: initial deposit
    annual_rate: annual interest rate as decimal
    years: investment duration in years
    frequency: compounding periods per year
    """

    if interest_type == "Simple Interest":
        total = principal * (1 + annual_rate * years)

    else:
        total = principal * (
            1 + annual_rate / frequency
        ) ** (frequency * years)

    interest = total - principal

    return total, interest


def generate_schedule(
    principal,
    annual_rate,
    years,
    frequency,
    interest_type
):
    """
    Generate period-by-period interest schedule.
    Supports a final fractional period.
    """

    total_periods = years * frequency

    full_periods = int(math.floor(total_periods + 1e-10))

    period_points = [0.0]

    for i in range(1, full_periods + 1):
        period_points.append(float(i))

    if not math.isclose(
        total_periods,
        full_periods,
        abs_tol=1e-9
    ):
        period_points.append(total_periods)

    rows = []

    previous_balance = principal

    for i, period in enumerate(period_points):

        elapsed_years = period / frequency

        total, cumulative_interest = calculate_interest(
            principal,
            annual_rate,
            elapsed_years,
            frequency,
            interest_type
        )

        if i == 0:
            period_interest = 0
        else:
            period_interest = total - previous_balance

        rows.append({
            "Period": i,
            "Time (Years)": elapsed_years,
            "Opening Balance": (
                principal if i == 0 else previous_balance
            ),
            "Interest Earned": period_interest,
            "Cumulative Interest": cumulative_interest,
            "Closing Balance": total
        })

        previous_balance = total

    return pd.DataFrame(rows)


# -------------------- HEADER -------------------------

st.title("💰 FinTech Interest Calculator")

st.write(
    "Calculate deposit returns using Simple Interest "
    "or Compound Interest."
)

st.divider()


# ------------------- USER INPUT ----------------------

st.sidebar.header("⚙️ Deposit Information")

principal = st.sidebar.number_input(
    "Principal - Deposit Amount (VND)",
    min_value=1.0,
    value=100000000.0,
    step=1000000.0
)

interest_rate = st.sidebar.number_input(
    "Annual Interest Rate (%)",
    min_value=0.0,
    max_value=100.0,
    value=6.0,
    step=0.1
)

term = st.sidebar.selectbox(
    "Term - Interest Calculation Frequency",
    [
        "Monthly",
        "Quarterly",
        "Semi-Annually",
        "Annually"
    ]
)

duration = st.sidebar.number_input(
    "Duration",
    min_value=0.01,
    value=12.0,
    step=1.0
)

duration_unit = st.sidebar.selectbox(
    "Duration Unit",
    ["Months", "Years"]
)

interest_type = st.sidebar.radio(
    "Interest Type",
    [
        "Simple Interest",
        "Compound Interest"
    ]
)


# ---------------- INPUT CONVERSION -------------------

frequency_map = {
    "Monthly": 12,
    "Quarterly": 4,
    "Semi-Annually": 2,
    "Annually": 1
}

frequency = frequency_map[term]

annual_rate = interest_rate / 100

if duration_unit == "Months":
    years = duration / 12
else:
    years = duration


# ------------------ CALCULATIONS ---------------------

total_amount, total_interest = calculate_interest(
    principal,
    annual_rate,
    years,
    frequency,
    interest_type
)

simple_total, simple_interest = calculate_interest(
    principal,
    annual_rate,
    years,
    frequency,
    "Simple Interest"
)

compound_total, compound_interest = calculate_interest(
    principal,
    annual_rate,
    years,
    frequency,
    "Compound Interest"
)


# ------------------ MAIN OUTPUT ----------------------

st.subheader("📊 Investment Results")

col1, col2, col3 = st.columns(3)

with col1:
    st.metric(
        label="Principal (Initial Deposit)",
        value=format_money(principal)
    )

with col2:
    st.metric(
        label="Total Interest Earned",
        value=format_money(total_interest)
    )

with col3:
    st.metric(
        label="Total Money Received",
        value=format_money(total_amount)
    )

st.success(
    f"After {duration:g} {duration_unit.lower()}, "
    f"your total received amount will be "
    f"{format_money(total_amount)}."
)

st.divider()


# ----------------- GROWTH CHART ----------------------

st.subheader("📈 Asset Growth Chart")

simple_df = generate_schedule(
    principal,
    annual_rate,
    years,
    frequency,
    "Simple Interest"
)

compound_df = generate_schedule(
    principal,
    annual_rate,
    years,
    frequency,
    "Compound Interest"
)

fig = go.Figure()

fig.add_trace(
    go.Scatter(
        x=simple_df["Time (Years)"],
        y=simple_df["Closing Balance"],
        mode="lines+markers",
        name="Simple Interest",
        line=dict(
            color="#3B82F6",
            width=3
        )
    )
)

fig.add_trace(
    go.Scatter(
        x=compound_df["Time (Years)"],
        y=compound_df["Closing Balance"],
        mode="lines+markers",
        name="Compound Interest",
        line=dict(
            color="#10B981",
            width=3
        )
    )
)

fig.update_layout(
    title="Asset Growth Over Time",
    xaxis_title="Duration (Years)",
    yaxis_title="Total Asset Value (VND)",
    hovermode="x unified",
    template="plotly_white",
    height=450
)

fig.update_yaxes(tickformat=",.0f")

st.plotly_chart(
    fig,
    use_container_width=True
)

st.divider()


# ----------------- COMPARISON ------------------------

st.subheader("⚖️ Simple vs Compound Interest")

comparison_data = pd.DataFrame({
    "Method": [
        "Simple Interest",
        "Compound Interest"
    ],
    "Principal": [
        principal,
        principal
    ],
    "Interest Earned": [
        simple_interest,
        compound_interest
    ],
    "Total Received": [
        simple_total,
        compound_total
    ]
})

st.dataframe(
    comparison_data.style.format({
        "Principal": "{:,.2f}",
        "Interest Earned": "{:,.2f}",
        "Total Received": "{:,.2f}"
    }),
    use_container_width=True,
    hide_index=True
)

difference = compound_total - simple_total

col1, col2 = st.columns(2)

with col1:
    st.metric(
        "Simple Interest Profit",
        format_money(simple_interest)
    )

with col2:
    st.metric(
        "Compound Interest Profit",
        format_money(compound_interest)
    )

if difference > 0:
    st.info(
        "Compound Interest generates "
        f"{format_money(difference)} more "
        "than Simple Interest."
    )

elif difference < 0:
    st.info(
        "Simple Interest generates "
        f"{format_money(abs(difference))} more "
        "than Compound Interest."
    )

else:
    st.info(
        "Both methods generate the same return."
    )

st.divider()


# -------------- DETAILED INTEREST TABLE -------------

st.subheader("📋 Detailed Interest Schedule")

schedule_df = generate_schedule(
    principal,
    annual_rate,
    years,
    frequency,
    interest_type
)

st.write(
    f"Interest calculation method: **{interest_type}**"
)

st.dataframe(
    schedule_df.style.format({
        "Time (Years)": "{:.4f}",
        "Opening Balance": "{:,.2f}",
        "Interest Earned": "{:,.2f}",
        "Cumulative Interest": "{:,.2f}",
        "Closing Balance": "{:,.2f}"
    }),
    use_container_width=True,
    hide_index=True
)


# ---------------- CSV EXPORT -------------------------

csv = schedule_df.to_csv(
    index=False
).encode("utf-8-sig")

st.download_button(
    label="📥 Download Interest Schedule",
    data=csv,
    file_name="interest_schedule.csv",
    mime="text/csv"
)

st.divider()


# ------------------ FORMULAS -------------------------

with st.expander("📚 Financial Formulas"):

    st.write("### Simple Interest")

    st.latex(r"I = P \times r \times t")

    st.latex(r"A = P(1 + rt)")

    st.write("### Compound Interest")

    st.latex(
        r"A = P\left(1+\frac{r}{n}\right)^{nt}"
    )

    st.write("""
    **Variables:**

    - P = Principal
    - r = Annual Interest Rate
    - t = Duration in Years
    - n = Compounding Frequency
    - I = Interest Earned
    - A = Total Amount Received
    """)


# ------------------- FOOTER --------------------------

st.divider()

st.caption(
    "FinTech Interest Calculator | "
    "Built with Python, Streamlit, Pandas and Plotly"
)

st.caption(
    "Note: This calculator assumes a fixed annual "
    "interest rate and excludes taxes, fees and "
    "early withdrawal penalties."
)
