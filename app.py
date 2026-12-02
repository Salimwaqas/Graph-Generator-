import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

st.title("Graph Generator")

st.warning("Enter Data To Create A Graph")

Category=st.text_input("Enter Category Name")
vaule=st.number_input("Enter Category Number")


if "data" not in st.session_state:
    st.session_state.data=[]

if st.button("Press"):
    st.session_state.data.append(
    {
        "Category":Category,
        "value":vaule
    }
)
    st.success("Data Added Successfully")

df=pd.DataFrame(st.session_state.data)
st.subheader("YOUR DATA")
st.dataframe(df)

graph_type=st.selectbox(
    "Select Graph Type",
    ["Bar Chart","Pie Chart"]
)
if st.button("Generate Graph"):
    fig,ax=plt.subplots()
    if graph_type =="Bar Chart":
        ax.bar(df["Category"],df["value"])
    elif graph_type =="Pie Chart":
        ax.pie(df["value"])
        labels=df["Category"]
    st.pyplot(fig)

