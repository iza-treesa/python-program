import streamlit as st
st.title("password analyser")
password=st.text_input("enter the password",type="password")
#st.button("validate")
if st.button("validate"):
    upper=lower=digit=special=False
    for ch in password:
        if ch.isupper():
            upper=True
        if ch.islower():
            lower=True
        elif ch.isdigit():
            digit=True
        else:
            special=True
    if len(password)>=8 and lower and upper and digit and special:
        st.success("strong password.THANK YOU")
    else:
        st.error("Invalid password")
        if len(password)<8:
            st.write("password must contain 8 characters")
        if not upper:
            st.write("password must contain uppercase")
        if not lower:
            st.write("password must contain lowercase")
        if not digit:
            st.write("password must contain digit")
        if not special:
            st.write("password must contain special")
    if A in password:
        a=A
            





