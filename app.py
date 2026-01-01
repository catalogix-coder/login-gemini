import streamlit as st

# --- KONFIGURASI ---
# Ganti dengan email pembeli Anda
ALLOWED_EMAILS = [
    "pembeli1@gmail.com",
    "didi@test.com",
    "client@yahoo.com"
]

# Ganti dengan Link Share Gemini Canvas/Gems Anda
GEMINI_LINK = "https://gemini.google.com/" 

# --- LOGIKA APLIKASI ---
def main():
    st.set_page_config(page_title="Login Akses", page_icon="🔒")
    
    if "is_logged_in" not in st.session_state:
        st.session_state["is_logged_in"] = False

    if not st.session_state["is_logged_in"]:
        login_page()
    else:
        dashboard_page()

def login_page():
    st.markdown("<h1 style='text-align: center;'>🔒 Akses Premium</h1>", unsafe_allow_html=True)
    st.write("---")
    
    col1, col2, col3 = st.columns([1,2,1])
    with col2:
        st.info("Silakan masukkan email yang Anda gunakan saat pembelian.")
        email_input = st.text_input("Email Terdaftar:")
        
        if st.button("Masuk", use_container_width=True):
            if email_input in ALLOWED_EMAILS:
                st.session_state["is_logged_in"] = True
                st.rerun()
            else:
                st.error("🚫 Email tidak terdaftar.")

def dashboard_page():
    st.sidebar.success("✅ Terverifikasi")
    
    st.title("Selamat Datang!")
    st.success("Terima kasih sudah membeli akses tools ini.")
    st.write("Silakan klik tombol di bawah untuk membuka Gemini Canvas.")
    
    # Tombol Link
    st.link_button("🚀 Buka Tools Gemini (Canvas)", GEMINI_LINK, type="primary")
    
    st.divider()
    if st.sidebar.button("Logout"):
        st.session_state["is_logged_in"] = False
        st.rerun()

if __name__ == "__main__":
    main()