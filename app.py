import streamlit as st
import requests
from dotenv import load_dotenv
from streamlit_lottie import st_lottie
from openai import OpenAI
import os

load_dotenv()

client = OpenAI(
    api_key=os.getenv("GROQ_API_KEY"),
    base_url="https://api.groq.com/openai/v1"
)

# animation
def load_lottie_url(url: str):
    r = requests.get(url)
    if r.status_code != 200:
        return None
    return r.json()

# UI
st.set_page_config(page_title="Customer Care Finder", page_icon="📞", layout="centered")

st.markdown('<h1 class="title">📞 Customer Care Finder</h1>', unsafe_allow_html=True)
st.markdown('<p class="subtitle">Get verified customer care support powered by LLaMA 3 + Groq ⚡</p>', unsafe_allow_html=True)

# Some more Animation code
lottieurl = "https://lottie.host/8b6606b8-49f4-4e42-bb57-8ef76945bd2f/bQqurmi6dA.json"
lottie_data = load_lottie_url(lottieurl)
if lottie_data:
    st_lottie(lottie_data, speed=1, width=800, height=400, key="animation")

# taking input
company_name = st.text_input("Enter the company name", placeholder="e.g., Amazon, Rapido, Flipkart")

# the main button
if st.button("🔍 Get Contact Info"):
    if company_name:
        with st.spinner("Talking to LLaMA 3..."):
            prompt = (
                f"You are a cybersecurity expert. First, give one daily cybersecurity tip. "
                f"Then, provide the verified customer care number and support info of {company_name}. "
                f"Avoid scam numbers and third-party services. Only share official details."
            )
            try:
                completion = client.chat.completions.create(
                    model="llama-3.1-8b-instant",
                    messages=[
                        {"role": "system", "content": "You are a funny and helpful assistant who only gives verified customer care info."},
                        {"role": "user", "content": prompt}
                    ],
                    temperature=0.9,
                    max_tokens=500
                )
                answer = completion.choices[0].message.content
                st.markdown(f'<div class="result-box">{answer}</div>', unsafe_allow_html=True)
            except Exception as e:
                st.error(f"❌ Error: {e}")
    else:
        st.warning("Please enter a company name.")

# tips and styling
st.markdown("""
<style>
.hover-box {
    position: fixed;
    bottom: 25px;
    right: 25px;
    z-index: 9999;
}
.hover-item {
    background-color: #ffffff;
    color: #2E3A59;
    padding: 12px 18px;
    margin-top: 10px;
    border-radius: 10px;
    box-shadow: 0 4px 14px rgba(0,0,0,0.1);
    font-size: 15px;
    font-weight: 500;
    cursor: pointer;
    transition: all 0.3s ease;
    text-align: center;
}
.hover-item:hover {
    background-color: #2E3A59;
    color: #ffffff;
    transform: scale(1.05);
}
.hover-item a {
    color: inherit;
    text-decoration: none;
    display: block;
}
.result-box {
    background-color: #f9fafc;
    border-left: 6px solid #4CAF50;
    border-radius: 10px;
    padding: 20px;
    margin-top: 25px;
    box-shadow: 0 2px 10px rgba(0,0,0,0.05);
}
</style>

<div class="hover-box">
    <div class="hover-item">
        <a href="https://forms.gle/S1T55XMdDSJeBBgD9" target="_blank">🎮 Wanna Play a Quiz?</a>
    </div>
    <div class="hover-item">
        <a href="https://forms.gle/WZGsFQ6F5HzfemFA6" target="_blank">💬 Give Feedback/Contact Us</a>
    </div>
    <div class="hover-item">
        <a href="https://www.instagram.com/glitchesbyashvika/" target="_blank">📷 Follow on Instagram</a>
    </div>
</div>
""", unsafe_allow_html=True)

st.markdown("### 🔐 Safety Tips")
st.markdown("""
- ✅ Always verify on official sites.  
- 🚫 Never share OTP or passwords.  
- 📧 Beware of fake support contacts.  
""")
