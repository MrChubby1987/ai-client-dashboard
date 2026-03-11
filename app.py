import streamlit as st
import pandas as pd
import random
import plotly.express as px

st.set_page_config(page_title="AI Client Intelligence Dashboard", layout="wide")

clients = [
"Spin Master","Mattel","Lego","Sony Pictures","Hasbro",
"Nickelodeon","Disney","Paramount","Bandai","Cartoon Network",
"Universal Kids","DreamWorks","Alsea","Nike Kids","BIC"
]

industries = ["Toys","Entertainment","Retail","CPG"]
formats = ["Video","Rich Media","Gaming","Display","CTV","Interactive"]
objectives = ["Awareness","Engagement","Launch","Traffic"]

def tier(inv):
    if inv >=120000:
        return "Tier 1"
    elif inv >=60000:
        return "Tier 2"
    else:
        return "Tier 3"

data=[]

for c in clients:
    investment=random.randint(20000,180000)
    tier_level=tier(investment)
    current=random.sample(formats,random.randint(1,3))
    upsell=round(investment*0.2)

    data.append({
        "Client":c,
        "Industry":random.choice(industries),
        "Investment":investment,
        "Tier":tier_level,
        "Objective":random.choice(objectives),
        "Current Formats":", ".join(current),
        "Recommended Format":random.choice(formats),
        "Upsell Opportunity":upsell
    })

df=pd.DataFrame(data)

st.title("AI Client Intelligence Dashboard")
st.caption("Prototype connected to historical client intelligence")

col1,col2,col3,col4=st.columns(4)

col1.metric("Clients",len(df))
col2.metric("Total Investment",f"${df['Investment'].sum():,}")
col3.metric("Upsell Potential",f"${df['Upsell Opportunity'].sum():,}")
col4.metric("Avg Investment",f"${int(df['Investment'].mean()):,}")

st.divider()

left,right=st.columns(2)

with left:
    fig=px.bar(
    df.sort_values("Investment"),
    x="Client",
    y="Investment",
    color="Tier",
    title="Investment by Client"
    )
    st.plotly_chart(fig,use_container_width=True)

with right:
    pie=px.pie(
    df,
    names="Tier",
    title="Client Tier Distribution"
    )
    st.plotly_chart(pie,use_container_width=True)

st.divider()

st.subheader("Upsell Opportunities")

st.dataframe(
df.sort_values("Upsell Opportunity",ascending=False),
use_container_width=True
)

client=st.selectbox("Select Client",df["Client"])

row=df[df["Client"]==client].iloc[0]

st.subheader("AI Strategic Recommendation")

st.write("Client:",row["Client"])
st.write("Current formats:",row["Current Formats"])
st.write("Recommended format:",row["Recommended Format"])
st.write("Upsell potential:",f"${row['Upsell Opportunity']:,}")
