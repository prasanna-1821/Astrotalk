
import streamlit as st
import requests

st.set_page_config(
    page_title="AstroTalk",
    page_icon="🔮",
    layout="centered"
)

API_URL = "http://127.0.0.1:8000/predict"

st.markdown("""
<style>
.stApp {
    background: linear-gradient(135deg, #160b35, #43246b);
    color: white;
}
h1 {
    color: #ffd166;
    text-align: center;
}
h3 {
    color: #ffd166;
}
</style>
""", unsafe_allow_html=True)

st.title("🔮 AstroTalk")
st.subheader("Discover Your Daily Horoscope ✨")

st.write("Enter your details to discover your zodiac predictions.")

name = st.text_input("Enter Your Name")

dob = st.date_input(
    "Select Your Date of Birth",
    min_value=__import__("datetime").date(1900, 1, 1),
    max_value=__import__("datetime").date.today()
)

if st.button("🔮 Get My Horoscope"):

    if not name.strip():
        st.warning("Please enter your name.")

    else:
        try:
            response = requests.post(
                API_URL,
                json={
                    "name": name,
                    "dob": str(dob)
                },
                timeout=10
            )

            if response.status_code == 200:

                data = response.json()

                st.success(f"Welcome {data['name']}!")

                st.markdown("---")

                st.header("✨ Your Astrology Report")

                st.subheader(
                    f"♈ Zodiac Sign: {data['zodiac_sign']}"
                )

                st.info(data["daily_horoscope"])

                col1, col2 = st.columns(2)

                with col1:
                    st.markdown("### ❤️ Love")
                    st.write(data["love"])

                    st.markdown("### 💼 Career")
                    st.write(data["career"])

                with col2:
                    st.markdown("### 🌿 Health")
                    st.write(data["health"])

                    st.markdown("### 🍀 Lucky Details")
                    st.write(
                        f"Lucky Number: {data['lucky_number']}"
                    )
                    st.write(
                        f"Lucky Colour: {data['lucky_colour']}"
                    )

            else:
                st.error(f"API Error: {response.text}")

        except requests.exceptions.ConnectionError:
            st.error("Backend is not running. Start FastAPI first.")

        except requests.exceptions.RequestException as e:
            st.error(f"Request failed: {e}")

st.markdown("---")
st.caption("AstroTalk | Astrology & Daily Horoscope 🔮")
