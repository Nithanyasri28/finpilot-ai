import streamlit as st
import matplotlib.pyplot as plt

# ---------------------------
# Page Config
# ---------------------------
st.set_page_config(page_title="FinPilot AI", layout="wide")

# ---------------------------
# Styling
# ---------------------------
st.markdown("""
    <style>
    .main {
        background-color: #0e1117;
        color: white;
    }
    .stMetric {
        background-color: #1c1f26;
        padding: 15px;
        border-radius: 10px;
    }
    </style>
""", unsafe_allow_html=True)

# ---------------------------
# Session State
# ---------------------------
if "show_report" not in st.session_state:
    st.session_state.show_report = False

# ---------------------------
# INPUT PAGE
# ---------------------------
if not st.session_state.show_report:

    st.title("💰 FinPilot AI")
    st.caption("Smart Personal Finance Dashboard")

    st.divider()

    col1, col2 = st.columns(2)

    with col1:
        age = st.number_input("Age", min_value=18, max_value=100)
        salary = st.number_input("Monthly Salary (₹)", min_value=0.0)

    with col2:
        savings = st.number_input("Current Savings (₹)", min_value=0.0)
        debt = st.number_input("Total Debt (₹)", min_value=0.0)

    st.subheader("💸 Expense Breakdown")

    col3, col4 = st.columns(2)

    with col3:
        rent = st.number_input("Rent (₹)", min_value=0.0)
        food = st.number_input("Food (₹)", min_value=0.0)

    with col4:
        travel = st.number_input("Travel (₹)", min_value=0.0)
        other = st.number_input("Other (₹)", min_value=0.0)

    total_expenses = rent + food + travel + other

    goal_option = st.selectbox(
        "🎯 Choose your goal",
        ["None", "Buy a Bike", "Buy a Car", "Buy a House", "Build Emergency Fund"]
    )

    st.divider()

    if st.button("🚀 Generate Financial Report", use_container_width=True):

        if salary == 0 or total_expenses == 0:
            st.error("Please enter valid income and expenses.")
        else:
            st.session_state.show_report = True
            st.session_state.data = {
                "salary": salary,
                "expenses": total_expenses,
                "savings": savings,
                "debt": debt,
                "rent": rent,
                "food": food,
                "travel": travel,
                "other": other,
                "goal": goal_option
            }

# ---------------------------
# REPORT PAGE
# ---------------------------
else:
    data = st.session_state.data

    salary = data["salary"]
    expenses = data["expenses"]
    current_savings = data["savings"]
    debt = data["debt"]

    savings = salary - expenses
    savings_rate = (savings / salary) * 100 if salary > 0 else 0
    emergency_fund = current_savings / expenses if expenses > 0 else 0
    net_worth = current_savings - debt

    st.title("📈 Financial Dashboard")
    st.caption("Your financial health at a glance")

    if st.button("⬅ Back"):
        st.session_state.show_report = False

    st.divider()

    # ---------------------------
    # METRICS
    # ---------------------------
    col1, col2, col3, col4 = st.columns(4)

    col1.metric("💰 Savings", f"₹{savings:.0f}")
    col2.metric("📊 Savings Rate", f"{savings_rate:.1f}%")
    col3.metric("🛡 Emergency Fund", f"{emergency_fund:.1f} mo")
    col4.metric("📦 Net Worth", f"₹{net_worth:.0f}")

    st.divider()

    # ---------------------------
    # INSIGHTS
    # ---------------------------
    st.subheader(" Insights")

    if savings_rate < 20:
        st.warning("⚠️ Your savings rate is low")
    else:
        st.success("✅ Good savings habit")

    if emergency_fund < 6:
        st.warning("⚠️ Build at least 6 months emergency fund")

    if debt > salary * 6:
        st.error("🚨 High debt risk")
    elif debt > salary * 3:
        st.warning("⚠️ Moderate debt risk")
    else:
        st.success("✅ Low debt risk")

    st.divider()

    # ---------------------------
    # CHARTS
    # ---------------------------
    col5, col6 = st.columns(2)

    with col5:
        st.subheader("📊 Income vs Expenses")
        fig1, ax1 = plt.subplots()
        ax1.bar(["Income", "Expenses", "Savings"], [salary, expenses, savings])
        st.pyplot(fig1)

    with col6:
        st.subheader("🥧 Expense Breakdown")
        fig2, ax2 = plt.subplots()
        ax2.pie(
            [data["rent"], data["food"], data["travel"], data["other"]],
            labels=["Rent", "Food", "Travel", "Other"],
            autopct='%1.1f%%'
        )
        ax2.axis('equal')
        st.pyplot(fig2)

    st.divider()

    # ---------------------------
    # SAVINGS FORECAST
    # ---------------------------
    st.subheader("📈 12-Month Savings Forecast")

    months = list(range(1, 13))
    forecast = [savings * m for m in months]

    fig3, ax3 = plt.subplots()
    ax3.plot(months, forecast, marker='o')
    st.pyplot(fig3)

    st.divider()

    # ---------------------------
    # GOAL PLANNING
    # ---------------------------
    st.subheader("🎯 Goal Planning")

    goals = {
        "Buy a Bike": 100000,
        "Buy a Car": 800000,
        "Buy a House": 5000000,
    }

    goal_option = data["goal"]

    if goal_option in goals:
        target = goals[goal_option]
        months_needed = target / savings if savings > 0 else 0

        st.info(f"Target: ₹{target}")
        st.write(f"Estimated Time: {months_needed:.1f} months")

    elif goal_option == "Build Emergency Fund":
        target = expenses * 6
        remaining = target - current_savings
        months_needed = remaining / savings if savings > 0 else 0

        st.info(f"Target: ₹{target:.0f}")
        st.write(f"Remaining: ₹{remaining:.0f}")
        st.write(f"Time Required: {months_needed:.1f} months")

    else:
        st.write("No goal selected.")

    st.divider()

    # ---------------------------
    # 🏆 FINANCIAL HEALTH SCORE
    # ---------------------------
    st.subheader("🏆 Financial Health Score")

    score = 0

    if savings_rate >= 20:
        score += 30
    if emergency_fund >= 6:
        score += 30
    if debt < salary * 3:
        score += 20
    if expenses < salary * 0.7:
        score += 20

    st.metric("Your Score", f"{score}/100")

    if score > 80:
        st.success("Excellent financial health!")
    elif score > 50:
        st.warning("You're doing okay, but can improve.")
    else:
        st.error("You need to improve your financial habits.")

    st.divider()

    # ---------------------------
    # 🧠 SMART FINANCIAL COACH
    # ---------------------------
    st.subheader(" Smart Financial Coach")

    advice = []

    if savings_rate < 20:
        advice.append("Increase your savings rate to at least 20%.")

    highest_expense = max({
        "Rent": data["rent"],
        "Food": data["food"],
        "Travel": data["travel"],
        "Other": data["other"]
    }, key=lambda x: {
        "Rent": data["rent"],
        "Food": data["food"],
        "Travel": data["travel"],
        "Other": data["other"]
    }[x])

    advice.append(f"You are spending the most on {highest_expense}. Try reducing it.")

    if debt > salary * 3:
        advice.append("Focus on reducing debt before investing.")

    if emergency_fund < 6:
        advice.append("Build at least 6 months emergency fund.")

    if savings > 0 and goal_option != "None":
        advice.append("Increase savings slightly to reach your goal faster.")

    for tip in advice:
        st.write(f"👉 {tip}")