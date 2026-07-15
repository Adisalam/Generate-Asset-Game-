import streamlit as st
import requests
import io
from PIL import Image

API_URL = "https://api-inference.huggingface.co/models/runwayml/stable-diffusion-v1.5"
headers = {"Authorization": f"Bearer {HF_TOKEN}"}

# Fungsi yang sudah diperbaiki dengan batas waktu tunggu (timeout)
def query_ai(prompt_text):
    
    gaya_game_profesional = "2d vector game asset, character sprite, flat color, solid background"
    prompt_gabungan = f"{prompt_text}, {gaya_game_profesional}"

    larangan_keras = "action pose, perspective view, 3d render, photorealistic, blurry, deformed hands"

    cleaned_prompt = prompt_gabungan.replace(" ", "%20")
    cleaned_negative = larangan_keras.replace(" ", "%20")

    url = f"https://image.pollinations.ai/p/{cleaned_prompt}?width=512&height=512&negative={cleaned_negative}&enhance=false"
    
    response = requests.get(url, timeout=25)
    if response.status_code == 200:
        return Image.open(io.BytesIO(response.content))
    else:
        raise Exception(f"Server sibuk, kode error: {response.status_code}")
    
# 2. TAMPILAN ANTARMUKA (UI STREAMLIT)
st.set_page_config(page_title="AI Game Asset Studio", layout="wide")
st.title("AI-Assisted Game Asset Studio")
st.write("Potong waktu produksi game studio kamu menggunakan teknologi AI Generatif.")

# Menu Navigasi di Samping (Sidebar)
menu = st.sidebar.selectbox("Pilih Fitur AI:", ["Texture Generator", "Character Generator"])

# TEXTURE GENERATOR 
if menu == "Texture Generator":
    st.header("Seamless Texture Generator")
    st.write("Buat tekstur dinding, tanah, atau material game dalam hitungan detik.")
    
    # Input dari user
    user_prompt = st.text_input(
        "Deskripsikan tekstur yang diinginkan (Gunakan Bahasa Inggris agar AI paham):", 
        "Medieval stone wall, seamless texture, Diffuse Map, Tiling Texture"
    )
    
    if st.button("Generate Tekstur"):
        with st.spinner("AI sedang merajut tekstur untukmu..."):
            try:
                # Panggil fungsi AI
                output_image = query_ai(user_prompt)
                
                # Tampilkan hasil gambar di web
                st.image(output_image, caption="Hasil Tekstur AI", width=400)
                
                # Button download
                buf = io.BytesIO()
                output_image.save(buf, format="PNG")
                byte_im = buf.getvalue()
                st.download_button(label="Download Tekstur (PNG)", data=byte_im, file_name="texture_ai.png", mime="image/png")
            except Exception as e:
                st.error(f"Gagal memproses gambar. AI mungkin sedang bangun/loading. Coba klik tombol sekali lagi! Error: {e}")

# --- FITUR 2: CHARACTER GENERATOR ---
elif menu == "Character Generator":
    st.header("Character Concept Art Generator")
    st.write("Buat konsep karakter yang menarik untuk game kamu")
    
    char_prompt = st.text_input(
        "Deskripsikan karaktermu (Gunakan Bahasa Inggris):", 
        "Cyberpunk ninja assassin, male, full body concept art, anime style, game character"
    )
    
    if st.button("Generate Karakter"):
        with st.spinner("AI sedang menggambar karakter..."):
            try:
                output_image = query_ai(char_prompt)
                st.image(output_image, caption="Hasil Karakter AI", width=400)
                
                buf = io.BytesIO()
                output_image.save(buf, format="PNG")
                byte_im = buf.getvalue()
                st.download_button(label="Download Karakter (PNG)", data=byte_im, file_name="character_ai.png", mime="image/png")
            except Exception as e:
                st.error("Gagal memproses. Silakan coba klik tombol sekali lagi!")