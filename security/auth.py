
import streamlit as st
USERS={"operator":"1234","commander":"9999"}
def authenticate():
    st.sidebar.subheader("Secure Login")
    user=st.sidebar.selectbox("User",USERS)
    pin=st.sidebar.text_input("PIN",type="password")
    if st.sidebar.button("Login"):
        if pin==USERS[user]:
            return True
        st.error("Invalid PIN")
    return False
