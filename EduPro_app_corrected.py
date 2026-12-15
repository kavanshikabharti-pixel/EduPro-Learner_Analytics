from pathlib import Path
import pandas as pd
import plotly.express as px
import streamlit as st

st.set_page_config(page_title="EduPro Analytics Dashboard", page_icon="📊", layout="wide")

st.markdown("""
<style>
.stApp {background: linear-gradient(135deg, #171329 0%, #251746 55%, #38205c 100%); color: #ffffff;}
h1, h2, h3 {color: #E9D5FF !important;}
div[data-testid="stMetric"] {background: linear-gradient(135deg, #542B83, #7543A6); border: 1px solid #A78BFA; padding: 22px; border-radius: 15px; box-shadow: 0 4px 15px rgba(0,0,0,0.25);}
div[data-testid="stMetricLabel"] {color: #E9D5FF !important;}
div[data-testid="stMetricValue"] {color: #FFFFFF !important;}
div[data-testid="stDataFrame"] {border: 1px solid #A78BFA; border-radius: 12px;}
</style>
""", unsafe_allow_html=True)

st.title("EduPro Learner Analytics Dashboard")
st.subheader("Learner Demographics and Course Enrollment Behavior Analysis")

PROJECT_ROOT = Path(__file__).resolve().parent.parent
DATA_FILE = PROJECT_ROOT / "data" / "EduPro_Master_Dataset.csv"

@st.cache_data
def load_data(file_path):
    data = pd.read_csv(file_path)
    data["TransactionDate"] = pd.to_datetime(data["TransactionDate"], errors="coerce")
    data["Amount"] = pd.to_numeric(data["Amount"], errors="coerce").fillna(0)
    return data

if not DATA_FILE.exists():
    st.error(f"Dataset file not found: {DATA_FILE}")
    st.stop()

df = load_data(str(DATA_FILE))

required_columns = [
    "Gender", "AgeGroup", "CourseCategory", "PaymentMethod", "TeacherName",
    "TransactionDate", "Amount", "CourseType", "CourseName", "CourseLevel",
    "TransactionID"
]
missing_columns = [c for c in required_columns if c not in df.columns]
if missing_columns:
    st.error("Missing required dataset columns: " + ", ".join(missing_columns))
    st.stop()

def options_for(column):
    return sorted(df[column].dropna().astype(str).unique().tolist())

st.sidebar.header("Dashboard Filters")
st.sidebar.caption("Keep all values selected to view the complete dataset.")

gender_options = options_for("Gender")
age_order = ["15-19", "20-24", "25-29", "30-35"]
age_available = options_for("AgeGroup")
age_options = [x for x in age_order if x in age_available] + [x for x in age_available if x not in age_order]
category_options = options_for("CourseCategory")
payment_options = options_for("PaymentMethod")
teacher_options = options_for("TeacherName")

selected_gender = st.sidebar.multiselect("Select Gender", gender_options, default=gender_options, key="filter_gender")
selected_age = st.sidebar.multiselect("Select Age Group", age_options, default=age_options, key="filter_age")
selected_category = st.sidebar.multiselect("Select Course Category", category_options, default=category_options, key="filter_category")
selected_payment = st.sidebar.multiselect("Select Payment Method", payment_options, default=payment_options, key="filter_payment")
selected_teacher = st.sidebar.multiselect("Select Teacher", teacher_options, default=teacher_options, key="filter_teacher")

filtered_df = df[
    df["Gender"].astype(str).isin(selected_gender)
    & df["AgeGroup"].astype(str).isin(selected_age)
    & df["CourseCategory"].astype(str).isin(selected_category)
    & df["PaymentMethod"].astype(str).isin(selected_payment)
    & df["TeacherName"].astype(str).isin(selected_teacher)
].copy()

st.success("Dataset loaded successfully!")
if filtered_df.empty:
    st.warning("No records match the selected filters. Please change or clear your filters.")
    st.stop()

c1, c2, c3 = st.columns(3)
c1.metric("Total Transactions", f"{len(filtered_df):,}")
c2.metric("Total Revenue", f"₹{filtered_df['Amount'].sum():,.2f}")
c3.metric("Average Transaction", f"₹{filtered_df['Amount'].mean():,.2f}")

st.subheader("Dataset Preview")
st.dataframe(filtered_df.head(10), use_container_width=True)

st.subheader("Download Filtered Dataset")
csv_data = filtered_df.to_csv(index=False).encode("utf-8")
st.download_button(
    "Download Data as CSV", csv_data, "EduPro_Filtered_Data.csv",
    "text/csv", key="download_filtered_csv"
)

# 1. Gender-wise enrollment
st.subheader("1. Gender-wise Enrollment Analysis")
gender_data = filtered_df["Gender"].value_counts().rename_axis("Gender").reset_index(name="Enrollments")
fig_gender = px.bar(gender_data, x="Gender", y="Enrollments", text="Enrollments", title="Enrollments by Gender")
st.plotly_chart(fig_gender, use_container_width=True, key="gender_enrollment_chart")

# 2. Age-group enrollment
st.subheader("2. Age Group Enrollment Analysis")
age_data = filtered_df["AgeGroup"].value_counts().reindex(age_options, fill_value=0).rename_axis("Age Group").reset_index(name="Enrollments")
fig_age = px.bar(age_data, x="Age Group", y="Enrollments", text="Enrollments", title="Enrollments by Age Group")
st.plotly_chart(fig_age, use_container_width=True, key="age_group_enrollment_chart")

# 3. Course category enrollment
st.subheader("3. Course Category-wise Enrollment Analysis")
category_data = filtered_df["CourseCategory"].value_counts().rename_axis("Course Category").reset_index(name="Enrollments").sort_values("Enrollments")
fig_category = px.bar(category_data, x="Enrollments", y="Course Category", orientation="h", text="Enrollments", title="Enrollments by Course Category")
st.plotly_chart(fig_category, use_container_width=True, key="course_category_enrollment_chart")

# 4. Monthly revenue
st.subheader("4. Monthly Revenue Trend")
month_names = ["January", "February", "March", "April", "May", "June", "July", "August", "September", "October", "November", "December"]
dated = filtered_df.dropna(subset=["TransactionDate"]).copy()
dated["MonthNumber"] = dated["TransactionDate"].dt.month
monthly_revenue = dated.groupby("MonthNumber")["Amount"].sum().reindex(range(1, 13), fill_value=0)
monthly_df = pd.DataFrame({"Month": month_names, "Revenue": monthly_revenue.values})
fig_monthly = px.line(monthly_df, x="Month", y="Revenue", markers=True, title="Monthly Revenue – 2025")
fig_monthly.update_xaxes(categoryorder="array", categoryarray=month_names)
st.plotly_chart(fig_monthly, use_container_width=True, key="monthly_revenue_chart")

# 5. Free vs paid revenue
st.subheader("5. Free vs Paid Course Revenue Analysis")
course_type_data = filtered_df.groupby("CourseType")["Amount"].sum().reindex(["Free", "Paid"], fill_value=0).rename_axis("Course Type").reset_index(name="Revenue")
fig_course_type = px.bar(course_type_data, x="Course Type", y="Revenue", text="Revenue", title="Revenue by Course Type")
st.plotly_chart(fig_course_type, use_container_width=True, key="course_type_revenue_chart")

# 6. Top 10 popular courses
st.subheader("6. Top 10 Most Popular Courses")
top_courses = filtered_df["CourseName"].value_counts().head(10).sort_values().rename_axis("Course Name").reset_index(name="Enrollments")
fig_top_courses = px.bar(top_courses, x="Enrollments", y="Course Name", orientation="h", text="Enrollments", title="Top 10 Courses by Enrollment")
st.plotly_chart(fig_top_courses, use_container_width=True, key="top_courses_chart")

# 7. Payment method analysis
st.subheader("7. Payment Method Analysis")
payment_data = filtered_df.groupby("PaymentMethod").agg(
    Transactions=("TransactionID", "count"),
    Revenue=("Amount", "sum")
).reset_index().sort_values("Revenue", ascending=False)
fig_payment = px.bar(payment_data, x="PaymentMethod", y="Revenue", text="Revenue", hover_data=["Transactions"], title="Revenue by Payment Method")
st.plotly_chart(fig_payment, use_container_width=True, key="payment_method_chart")
st.dataframe(payment_data, use_container_width=True)

# 8. Course-level revenue
st.subheader("8. Course Level-wise Revenue Analysis")
level_data = filtered_df.groupby("CourseLevel")["Amount"].sum().reindex(
    ["Beginner", "Intermediate", "Advanced"], fill_value=0
).rename_axis("Course Level").reset_index(name="Revenue")
fig_level = px.bar(level_data, x="Course Level", y="Revenue", text="Revenue", title="Revenue by Course Level")
st.plotly_chart(fig_level, use_container_width=True, key="course_level_revenue_chart")

st.divider()
st.caption("EduPro Learner Analytics Dashboard | Data Analysis Project | 2025")
