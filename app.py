import streamlit as st
import socket

st.title("🔐 Real-Time Port Scanner")

target = st.text_input("Enter Target IP or Domain")

if st.button("Scan Ports") and target:
    st.write("Scanning...")

    open_ports = []

    for port in range(20, 1025):
        sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        sock.settimeout(0.5)

        result = sock.connect_ex((target, port))
        if result == 0:
            open_ports.append(port)
        sock.close()

    if open_ports:
        st.success(f"Open Ports Found: {open_ports}")
    else:
        st.warning("No open ports found.")
