import streamlit as st
from database import supabase

st.title("Wardrobe")

name = st.text_input("Clothing Name")

category = st.selectbox(
    "Category",
    ["top", "bottom", "shoe"]
)

if st.button("Add Item"):

    supabase.table("wardrobe").insert({
        "name": name,
        "category": category
    }).execute()

    st.success("Added to wardrobe")

st.divider()

st.subheader("Current Wardrobe")

items = supabase.table("wardrobe").select("*").execute().data

for item in items:
    st.write(item["category"].upper(), "-", item["name"])