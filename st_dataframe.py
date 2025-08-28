import streamlit as st
import plotly.express as px
import pandas as pd

students={
    "Name":["bhav","palak","sahil"],
    "age":[34,78,98],
    "city":["jalandhar","ludhiana","chandigarh"],
    "total":[85,63,79]
}

df=pd.DataFrame(students)
st.dataframe(df)
fig=px.bar(df,x="Name",y="total",color="city",text="total",title="students total marks")
st.plotly_chart(fig)