import streamlit as st
import pandas as pd
if "colors" not in st.session_state:
    st.session_state.colors = {
        "Червен": 0,
        "Син": 0,
        "Зелен": 0,
        "Жълт": 0
    }


color = st.selectbox(
    "Любим цвят:",
    list(st.session_state.colors.keys())
)

# Бутон и логика
if st.button("Запази избора"):
    st.session_state.colors[color] += 1
    st.success("Изборът е записан!") 
  
colors_df = pd.DataFrame.from_dict(
    st.session_state.colors,
    orient="index",
    columns=["Брой"]
)

st.dataframe(colors_df)
st.dataframe(colors_df)
st.subheader("📈 Графика")
st.bar_chart(colors_df)
