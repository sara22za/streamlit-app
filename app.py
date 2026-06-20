import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

st.title(" My First Streamlit App")
st.write("Welcome! This app shows a simple sales chart.")

data = pd.DataFrame({
    "Month": ["Jan", "Feb", "Mar", "Apr", "May"],
    "Sales": [200, 350, 300, 500, 450]
})

st.dataframe(data)

fig, ax = plt.subplots()
ax.bar(data["Month"], data["Sales"], color="teal")
ax.set_title("Monthly Sales")
st.pyplot(fig)