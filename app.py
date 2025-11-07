import streamlit as st
import requests
from dotenv import load_dotenv
from streamlit_lottie import st_lottie
import openai
import os

# Load environment variables if needed
load_dotenv("C:/Users/ashvi/OneDrive/Desktop/securitycontact/app.env")

openai.api_key = os.getenv("key")

openai.api_key = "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"
  # 🔁 Replace with your Groq API key
openai.api_base = "https://api.groq.com/openai/v1"  # ✅ Groq's base URL

# Load Lottie animation
def load_lottie_url(url: str):
    r = requests.get(url)
    if r.status_code != 200:
        return None
    return r.json()

# Custom CSS styling
st.markdown("""""", unsafe_allow_html=True)

# Title & description
st.markdown('<h1 class="title">📞 Customer Care Finder</h1>', unsafe_allow_html=True)
st.markdown('<p class="subtitle">Get verified customer care support powered by LLaMA 3 + Groq ⚡</p>', unsafe_allow_html=True)

# Lottie animation
lottieurl = "https://lottie.host/8b6606b8-49f4-4e42-bb57-8ef76945bd2f/bQqurmi6dA.json"
lottie_data = load_lottie_url(lottieurl)
if lottie_data:
    st_lottie(lottie_data, speed=1, width=800, height=400, key="animation")

# Text input
company_name = st.text_input("Enter the company name", placeholder="e.g., Amazon, Rapido, Flipkart")

# Submit button
if st.button("🔍 Get Contact Info"):
    if company_name:
        with st.spinner("Talking to LLaMA 3..."):
            prompt = f"you are a cybersecurity expert and give a cyber security tip for daily use, then Give me the verified customer care number and support info of {company_name}. Avoid scam numbers and third-party services. Ensure the website you go to has https and the lock symbol. Moreover, the name of the webste should contain the name of the brand exactly with no deviation at all. if there are a lot of spelling mistakes on the website, it is a fake one and don't go there. If there are negative reviews related to customer service like if they ask money before giving information, warn the user."
            try:
                response = openai.ChatCompletion.create(
                    model="llama-3.1-8b-instant",
                    messages=[
                        {"role": "system", "content": "You are a funny and helpful assistant who gives only verified customer care numbers."},
                        {"role": "user", "content": prompt}
                    ],
                    temperature=0.9,
                    max_tokens=500
                )
                answer = response['choices'][0]['message']['content']
                st.markdown(f'<div class="result-box">{answer}</div>', unsafe_allow_html=True)
            except Exception as e:
                st.error(f"❌ Error: {e}")
    else:
        st.warning("Please enter a company name.")

# Tips section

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
        <a href="https://www.instagram.com/glitchesbyashvika/">📷 Follow on Instagram</a>
    </div>
</div>
""", unsafe_allow_html=True)
st.markdown("### 🔐 Safety Tips")
st.markdown("""
- ✅ Always verify on official sites.
- 🚫 Never share OTP or passwords.
- 📧 Beware of fake support contacts.
""")