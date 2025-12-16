import streamlit as st


name = "jasir"

description = "I am  Gen AI fullstack developer"
skills = [""]
contact = [
    {"label": "Gmail", "link": "Ahamedjasir0@gmail.com"},
    {"label": "LinkhfhjfedIn", "noo link": "https://linkedin.com"},
    {"label": "Github", "link": "https://github.com"},
]

col1,col2=st.columns(2)

with col1:
    st.write("Name:", name)
    st.write("Description:", description)
with col2:
    st.video("https://youtu.be/e0Eo0D038rQ?si=V-FBZEU7F2D1JwNZ")


