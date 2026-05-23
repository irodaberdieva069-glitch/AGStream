import streamlit as st

# Sahifa sarlavhasi
st.title("Maxsus xabar")

# Kodni saqlash uchun state
if 'authenticated' not in st.session_state:
    st.session_state.authenticated = False

if not st.session_state.authenticated:
    # Kod kiritish maydoni
    user_input = st.text_input("Iltimos, kodni kiriting:", type="password")
    
    if st.button("Tekshirish"):
        if user_input == "7777":
            st.session_state.authenticated = True
            st.rerun()
        else:
            st.error("Xato kod! Qayta urinib ko'ring.")
else:
    # Yashirin xabar
    st.balloons()
    st.success("Salom! Men sizga aytmoqchimanki, sizni yaxshi ko'rib qoldim! ❤️")
