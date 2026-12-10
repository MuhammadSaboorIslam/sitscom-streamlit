import streamlit as st

DESTINATION = "https://sitscom.vercel.app?redirect=steamlit"

st.set_page_config(page_title="Sitscom", page_icon="🎉")
st.title("🎉 You're on your way!")
st.write("Taking you to Sitscom...")
st.balloons()
st.markdown(f"[Continue to Sitscom]({DESTINATION})")
st.html(
    f"""
    <script>
      setTimeout(() => window.location.replace("{DESTINATION}"), 1800);
    </script>
    """,
    unsafe_allow_javascript=True,
)
