import streamlit as st
import pandas as pd
import plotly.express as px

st.set_page_config(page_title="Google Play Store App Insights", page_icon="📱", layout="wide")
st.title("📱 Google Play Store — App Insights Dashboard")
st.caption("Exploratory analysis of the supplied Google Play Store dataset. Installs are bucket lower bounds, not exact counts.")

@st.cache_data
def load_data():
    return pd.read_csv("data/googleplaystore_cleaned.csv", parse_dates=["Last_Updated_Date"])

df = load_data()
with st.sidebar:
    st.header("Dashboard filters")
    categories = st.multiselect("Category", sorted(df.Category.dropna().unique()), default=[])
    app_type = st.multiselect("App type", sorted(df.Type.dropna().unique()), default=[])
    content = st.multiselect("Content rating", sorted(df["Content Rating"].dropna().unique()), default=[])

f = df.copy()
if categories: f = f[f.Category.isin(categories)]
if app_type: f = f[f.Type.isin(app_type)]
if content: f = f[f["Content Rating"].isin(content)]

c1,c2,c3,c4 = st.columns(4)
c1.metric("App records", f"{len(f):,}")
c2.metric("Average rating", f"{f.Rating.mean():.2f}" if f.Rating.notna().any() else "N/A")
c3.metric("Total reviews", f"{f.Reviews_num.sum():,.0f}")
c4.metric("Categories", f"{f.Category.nunique():,}")

st.subheader("Category performance")
left,right = st.columns(2)
cat_installs = f.groupby("Category",as_index=False).Installs_num.sum().sort_values("Installs_num",ascending=False).head(10)
left.plotly_chart(px.bar(cat_installs,x="Installs_num",y="Category",orientation="h",title="Top categories by summed install lower bounds"),use_container_width=True)
cat_rating = f.groupby("Category",as_index=False).agg(avg_rating=("Rating","mean"),apps=("App","count"))
cat_rating = cat_rating[cat_rating.apps>=20].nlargest(10,"avg_rating")
right.plotly_chart(px.bar(cat_rating,x="avg_rating",y="Category",orientation="h",title="Highest average-rated categories (20+ records)",range_x=[0,5]),use_container_width=True)

st.subheader("User engagement and pricing")
left,right = st.columns(2)
type_reviews = f.groupby("Type",as_index=False).Reviews_num.mean()
left.plotly_chart(px.bar(type_reviews,x="Type",y="Reviews_num",title="Average reviews by app type"),use_container_width=True)
paid=f[(f.Type=="Paid") & f.Price_num.notna()]
right.plotly_chart(px.scatter(paid,x="Price_num",y="Rating",hover_name="App",title="Paid app price vs rating",opacity=.6),use_container_width=True)

st.subheader("App size and installs")
size=f.dropna(subset=["Size_MB","Installs_num"]).copy()
size["Size band"]=pd.cut(size.Size_MB,[0,5,10,20,50,100],labels=["0–5 MB","5–10 MB","10–20 MB","20–50 MB","50–100 MB"])
size_summary=size.groupby("Size band",observed=True,as_index=False).agg(median_installs=("Installs_num","median"),avg_rating=("Rating","mean"),apps=("App","count"))
left,right=st.columns(2)
left.plotly_chart(px.bar(size_summary,x="Size band",y="median_installs",title="Median install bucket by app size"),use_container_width=True)
right.plotly_chart(px.bar(size_summary,x="Size band",y="avg_rating",title="Average rating by app size",range_y=[0,5]),use_container_width=True)

st.subheader("Update activity")
monthly=f.dropna(subset=["Last_Updated_Date"]).groupby(f.Last_Updated_Date.dt.to_period("M").astype(str)).size().reset_index(name="app_records")
monthly.columns=["month","app_records"]
st.plotly_chart(px.line(monthly,x="month",y="app_records",markers=True,title="Records by last-updated month"),use_container_width=True)

st.subheader("Top apps by reviews")
top=f.nlargest(15,"Reviews_num")[["App","Category","Rating","Reviews_num","Installs_num","Type"]]
st.dataframe(top,use_container_width=True,hide_index=True)

st.info("Limitations: this dataset has no review text, revenue, impression, conversion, retention, or multiple dated snapshots per app. Therefore sentiment, actual revenue, retention, and update intervals cannot be measured from this file alone.")
