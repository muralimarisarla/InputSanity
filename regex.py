#pip install streamlit
import streamlit as st
import re
st.markdown(" ### user information form with validation ")

def validate_input(pattern,text):
    return re.fullmatch(pattern,text)
name=st.text_input("enter your name ")
name_valid=validate_input("^[A-Za-z ]+$",name)

dob=st.text_input("enter your dob (mm-dd-yyyy)")
dob_valid=validate_input(r"\b[0-9]{2}-[0-9]{2}-[0-9]{4}\b",dob)

mail=st.text_input("enter your email id ")
mail_valid=validate_input("[a-zA-Z0-9_]+@[a-zA-Z0-9]+.[a-zA-Z]{2,3}",mail)

mobile=st.text_input("enter your 10 digit mobile num ")
mobile_valid=validate_input("[0-9]{10}",mobile)

aadhar=st.text_input("enter your aadhar num ")
aadhar_valid=validate_input(r"\b\d{12}\b",aadhar)

exp=st.text_input("enter your exp ")
exp_valid=validate_input(r"^\d{1}$",exp)                                          

if st.button("Submit"):
    if all([name_valid,dob_valid,mail_valid,mobile_valid,aadhar_valid,exp_valid]):
        st.success("All inputs are in valid format")
        st.markdown(f"**name:** {name}")
        st.markdown(f"**dob:** {dob}")
        st.markdown(f"**mail:** {mail}")
        st.markdown(f"**mobile:** {mobile}")
        st.markdown(f"**aadhar:** {aadhar}")
        st.markdown(f"**exp:** {exp}")
    else:
        st.error("you dont fill some entry in the right format")
    if name and not name_valid:
        st.warning("name should be only in string format and should not be empty")
    if dob and not dob_valid:
        st.warning("dob should be only in string format and should not be empty")
    if mail and not mail_valid:
        st.warning("mail should be only in string format and should not be empty")
    if mobile and not mobile_valid:
        st.warning("mobile should be only in num format and should not be empty")
    if aadhar and not aadhar_valid:
        st.warning("mobile should be only in num format and should not be empty")
    if exp and not exp_valid:
        st.warning("exp should be only in num format and should not be empty")




