import streamlit as st
import pandas as pd
from supabase import create_client

SUPABASE_URL = "https://rqsmmownaockqlizsavt.supabase.co"
SUPABASE_KEY = "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJpc3MiOiJzdXBhYmFzZSIsInJlZiI6InJxc21tb3duYW9ja3FsaXpzYXZ0Iiwicm9sZSI6ImFub24iLCJpYXQiOjE3NjYwNDEwNTMsImV4cCI6MjA4MTYxNzA1M30.NouroHThb9_BqnHgDeIkbYBCpcFTzAxvyApjvixvvTQ"

supabase = create_client(SUPABASE_URL, SUPABASE_KEY)

st.title("HDFC BANK (supabase)")
menu = ("REGISTER","VIEW")
choice = st.sidebar.selectbox("Menu", menu)

if choice == "REGISTER":
    name=st.text_input("Enter name")
    age=st.number_input("Age",min_value=18)
    account=int(st.number_input("ACCOUNT NUMBER"))
    bal=st.number_input("BALANCE",min_value=500)
    if st.button("SAVE"):
        supabase.table("users").insert({
            "name":name,
            "age":age,
            "account":account,
            "balance":bal}).execute()
        st.success("user added successfully")

if choice == "VIEW":
    st.subheader("view users")
    data = supabase.table("users").select("*").execute()
    df = pd.DataFrame(data.data)
    st.dataframe(df)

