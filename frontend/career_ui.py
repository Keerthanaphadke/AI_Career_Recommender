import streamlit as st
import requests

# -----------------------------
# Streamlit Page Configuration
# -----------------------------
st.set_page_config(
    page_title="AI Career Recommender",
    page_icon="🎯",
    layout="centered"
)

st.markdown("""
<style>
.title {
    font-size: 40px;
    color: #2E86C1;
    text-align: center;
    font-weight: bold;
}
.subtitle {
    text-align: center;
    color: #888;
    font-size: 16px;
    margin-bottom: 20px;
}
</style>
""", unsafe_allow_html=True)

st.markdown('<div class="title">🎓 AI Career Recommender</div>', unsafe_allow_html=True)
st.markdown('<div class="subtitle">Find your ideal career path using AI</div>', unsafe_allow_html=True)

# -----------------------------
# User Inputs
# -----------------------------
st.header("Tell us about yourself 👇")
name = st.text_input("Your Name")
email = st.text_input("email")
password=st.text_input("password", type="password")
skills=st.text_area("skills")
interests = st.text_input("What are your interests?")

# -----------------------------
# Backend Connection
# -----------------------------
if st.button("🚀 Generate Career Path"):
    if not name or not email or not password or not skills or not interests:
        st.warning("Please fill out all fields before submitting.")
    else:
        with st.spinner("Analyzing your inputs and generating AI career path..."):
            try:
                # Create user payload
                user_data = {
                    "name": name,
                    "email": email,
                    "password": password,
                    "skills": skills,
                    "interests": interests
                }

                # st.write("📦 Sending data to backend:", user_data)

                # Create user first
                user_response = requests.post("http://127.0.0.1:8000/users/", json=user_data)

                if user_response.status_code not in [200, 201]:
                    st.error(f"❌ Failed to create user: {user_response.text}")
                else:
                    st.success("✅ User successfully created!")

                    # Now generate AI career recommendation
                    career_payload = {
                        "skills": skills,
                        "interests": interests
                    }
                    career_response = requests.post("http://127.0.0.1:8000/career/recommend", json=career_payload)

                    if career_response.status_code == 200:
                        result = career_response.json()
                        st.success("✅ AI Recommendation Ready!")
                        st.markdown("### 🧠 Career Recommendation:")
                        st.markdown(result["recommendation"])  
                        
                    else:
                        st.error(f"❌ Error generating recommendation: {career_response.text}")

            except Exception as e:
                st.error(f"⚠️ Unable to connect to backend: {e}")
