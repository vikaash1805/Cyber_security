import streamlit as st
import requests

API_KEY = "d2c79a58e4b4f1bdc7972b257fcf8ad03cff9246dc74c7c0c1423e795146165f"
VT_URL = "https://www.virustotal.com/api/v3/urls"

def scan_url(url):
    headers = {"x-apikey": API_KEY}
    data = {"url": url}
    resp = requests.post(VT_URL, headers=headers, data=data)
   
    try:
        return resp.json()
    except ValueError:
        return {"error": "invalid json response", "status_code": resp.status_code, "text": resp.text}


st.title("Malware and Phishing URL Scanner")
st.write("Check a URL for malware/phishing using VirusTotal (API v3)")
url = st.text_input("Enter a website URL here:")
if st.button("Scan This"):
    if url:
        st.info("Scanning URL — please wait...")
        result = scan_url(url)
        st.subheader("Scan result")
        st.json(result)
    else:
        st.error("Please enter a URL before scanning.")