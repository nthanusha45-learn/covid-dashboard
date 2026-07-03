import streamlit as st
import pandas as pd
import numpy as np
import plotly.express as px

st.set_page_config(page_title="COVID-19 Dashboard", layout="wide", page_icon="🦠")

st.image("images/banner.png", use_container_width=True)
st.title("🦠 COVID-19 Impact & Awareness Dashboard")
st.markdown("Track cases, deaths, and the importance of masks & social distancing — interactively.")


@st.cache_data
def load_data():
    df = pd.read_csv("data/owid-covid-data.csv")
    df['date'] = pd.to_datetime(df['date'])
    non_countries = ['World', 'Asia', 'Europe', 'Africa', 'North America',
                      'South America', 'Oceania', 'European Union']
    df = df[~df['location'].isin(non_countries)]
    df['total_cases'] = df['total_cases'].fillna(0)
    df['total_deaths'] = df['total_deaths'].fillna(0)
    return df


df = load_data()
latest = df.sort_values('date').groupby('location').tail(1)

tab1, tab2, tab3, tab4 = st.tabs(["🌍 Overview", "📈 Trends", "🧮 Compare Countries", "🛡️ Safety Tips"])

with tab1:
    col1, col2, col3 = st.columns(3)
    col1.metric("Total Countries", latest['location'].nunique())
    col2.metric("Global Cases", f"{int(latest['total_cases'].sum()):,}")
    col3.metric("Global Deaths", f"{int(latest['total_deaths'].sum()):,}")

    st.subheader("Top 10 Countries by Deaths per Million")
    top10 = latest.dropna(subset=['total_deaths_per_million']).sort_values(
        'total_deaths_per_million', ascending=False).head(10)
    fig = px.bar(top10, x='total_deaths_per_million', y='location', orientation='h',
                 color='total_deaths_per_million', color_continuous_scale='Reds')
    st.plotly_chart(fig, use_container_width=True)

with tab2:
    st.subheader("Case Trend Over Time")
    countries = st.multiselect("Pick countries", sorted(df['location'].unique()),
                                default=["India", "United States", "Brazil"])
    if countries:
        trend = df[df['location'].isin(countries)]
        fig2 = px.line(trend, x='date', y='total_cases', color='location')
        st.plotly_chart(fig2, use_container_width=True)
    else:
        st.info("Select at least one country to see the trend.")

with tab3:
    st.subheader("Compare Two Countries")
    c1, c2 = st.columns(2)
    country_a = c1.selectbox("Country A", sorted(df['location'].unique()), index=0)
    country_b = c2.selectbox("Country B", sorted(df['location'].unique()), index=1)

    if st.button("Compare Now"):
        a = latest[latest['location'] == country_a].iloc[0]
        b = latest[latest['location'] == country_b].iloc[0]
        colA, colB = st.columns(2)
        colA.metric(f"{country_a} - Total Cases", f"{int(a['total_cases']):,}")
        colB.metric(f"{country_b} - Total Cases", f"{int(b['total_cases']):,}")
        colA.metric(f"{country_a} - Deaths", f"{int(a['total_deaths']):,}")
        colB.metric(f"{country_b} - Deaths", f"{int(b['total_deaths']):,}")

with tab4:
    st.subheader("🛡️ Safety Guidelines")
    st.markdown("""
    - 😷 Wear a mask in crowded/indoor spaces
    - 🧴 Sanitize hands frequently
    - 📏 Maintain social distancing (1-2 meters)
    - 💉 Stay updated on vaccinations
    """)
    if st.button("Show Awareness Poster"):
        st.image("images/banner.png", caption="Stay safe, stay masked 😷", use_container_width=True)

st.markdown("---")
st.caption("Data source: Our World in Data | Built with Streamlit")
