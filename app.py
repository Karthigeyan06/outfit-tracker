import streamlit as st
from database import supabase
from datetime import date

st.title("Outfit Tracker")

# get wardrobe items
wardrobe = supabase.table("wardrobe").select("*").execute().data

tops = [i for i in wardrobe if i["category"] == "top"]
bottoms = [i for i in wardrobe if i["category"] == "bottom"]
shoes = [i for i in wardrobe if i["category"] == "shoe"]

top_names = [i["name"] for i in tops]
bottom_names = [i["name"] for i in bottoms]
shoe_names = [i["name"] for i in shoes]

st.subheader("Select today's outfit")

top = st.selectbox("Top", top_names)
bottom = st.selectbox("Bottom", bottom_names)
shoe = st.selectbox("Shoes", shoe_names)

if st.button("Save Outfit"):

    top_id = next(i["id"] for i in tops if i["name"] == top)
    bottom_id = next(i["id"] for i in bottoms if i["name"] == bottom)
    shoe_id = next(i["id"] for i in shoes if i["name"] == shoe)

    supabase.table("outfits").insert({
        "date": str(date.today()),
        "top_id": top_id,
        "bottom_id": bottom_id,
        "shoe_id": shoe_id
    }).execute()

    st.success("Outfit saved")

st.divider()

st.subheader("Outfit History")

outfits = supabase.table("outfits").select("*").order("date", desc=True).execute().data

for outfit in outfits:

    top_item = supabase.table("wardrobe").select("name").eq("id", outfit["top_id"]).execute().data
    bottom_item = supabase.table("wardrobe").select("name").eq("id", outfit["bottom_id"]).execute().data
    shoe_item = supabase.table("wardrobe").select("name").eq("id", outfit["shoe_id"]).execute().data

    st.write("Date:", outfit["date"])
    st.write("Top:", top_item[0]["name"])
    st.write("Bottom:", bottom_item[0]["name"])
    st.write("Shoes:", shoe_item[0]["name"])
    st.divider()