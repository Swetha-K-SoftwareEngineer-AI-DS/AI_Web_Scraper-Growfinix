import streamlit as st
from scraper import get_html
from parser import extract_information

st.set_page_config(
    page_title="Intelligent AI Web Scraper",
    page_icon="🤖"
)

st.title("🤖 Intelligent AI Web Scraper")

url = st.text_input("Enter Website URL")

query = st.text_area(
    "What information do you want to extract?"
)

if st.button("Extract Information"):

    if url and query:

        with st.spinner("Downloading webpage..."):
            text = get_html(url)

        with st.spinner("Analyzing with AI..."):
            result = extract_information(text, query)

        st.success("Extraction Complete!")

        st.subheader("Result")
        st.write(result)

    else:
        st.warning("Please enter both URL and query.")