import streamlit as st
import requests

st.title("🔗 URL Shortener")

url = st.text_input("Enter Your Long URL:")

if st.button("Shorten URL", type="primary"):
    if url:
        short_url = requests.get(
            f"http://tinyurl.com/api-create.php?url={url}"
        ).text
        st.success("⛓️‍💥 Short URL Generated!")
        st.code(short_url)
    else:
        st.warning("Please enter a valid URL")
