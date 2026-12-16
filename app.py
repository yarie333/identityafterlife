
import streamlit as st

st.set_page_config(
    page_title="IdentityAfterlife",
    page_icon="🛡️",
    layout="wide"
)

st.title("IdentityAfterlife")

st.subheader("Identity and Access Management Security Assessment")

st.markdown("""
IdentityAfterlife is a cybersecurity research project designed
to identify residual access risks associated with employee
offboarding and inactive identities.
""")

st.info("Project Status: Week 1 — Foundation and Development")

st.header("Project Objectives")

st.markdown("""
- Identify active accounts belonging to former employees.
- Detect orphaned accounts and retained privileges.
- Assess employee offboarding security gaps.
- Support identity risk assessment and remediation.
""")

st.divider()

st.caption(
    "Developed by Progress Nyaradzo Ngirivana | "
    "Cybersecurity Research Fellow | ChiEAC"
)
