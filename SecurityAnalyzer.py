import streamlit as st
import pandas as pd
import platform
import subprocess
import os

os_type=platform.system()
st.write(f"Detecteted type: {os_type}")

def run_cmd(cmd):
    result=subprocess.run(cmd,shell=True, capture_output=True, text=True)
    return result

# USer Audit
st.subheader("user and Permission audit: ")

if os_type=="Windows":
    users=run_cmd("net user")
    st.text(users)

#file permisiion audit
folder=os.path.expanduser("~")
try:
    files=os.listdir(folder)
except Exception as e:
    st.error(f"Error listing files: {e}")
    files=[]

for f in files[:50]:
    try:
        file_path=os.path.join(folder,f)
        acl_output=run_cmd(f'powershell -Command "Get-Acl -Path \'{file_path}\' | Format-List"')
        st.text(acl_output.stdout[:200])
    except Exception as e:
        st.warning(f"Could not get ACL for {f}: {e}")
