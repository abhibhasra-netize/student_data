import streamlit as st
import pandas as pd
import sqlite3

st.title(" Employee Management")

conn = sqlite3.connect("a.db")
c = conn.cursor()
c.execute("""
CREATE TABLE IF NOT EXISTS emp (
    id INTEGER PRIMARY KEY,
    username TEXT not null, 
    paassword TEXT not null
)
""")
conn.commit()

id = st.number_input("Employee ID", step=1)
username = st.text_input("Username")
password = st.text_input("Password", type="password")

if st.button("Add Employee"):
    c.execute("INSERT INTO emp VALUES (?,?,?)", (id, username, password))
    conn.commit()
    st.success("Employee Added")

if st.button("Show Employees"):
    df = pd.read_sql_query("SELECT * FROM emp", conn)
    st.dataframe(df)