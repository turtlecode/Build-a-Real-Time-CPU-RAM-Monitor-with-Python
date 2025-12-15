
import streamlit as st
import psutil
import time

st.set_page_config(
    page_title="CPU & RAM Monitor",
    page_icon="📊",
    layout="centered"
)

st.title("📊 CPU & RAM Usage")

cpu_bar = st.progress(0, text="CPU Usage")
ram_bar = st.progress(0, text="RAM Usage")

while True:
    cpu = psutil.cpu_percent(interval=1)
    ram = psutil.virtual_memory().percent

    cpu_bar.progress(int(cpu), text=f"CPU Usage: {cpu}%")
    ram_bar.progress(int(ram), text=f"RAM Usage: {ram}%")

    time.sleep(1)
