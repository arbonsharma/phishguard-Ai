
import streamlit as st

from detectors.url_detector import analyze_url
from detectors.email_detector import analyze_email


st.set_page_config(
    page_title="PhishGuard AI",
    layout="wide"
)


if "url_scans" not in st.session_state:
    st.session_state.url_scans = 0

if "email_scans" not in st.session_state:
    st.session_state.email_scans = 0

if "threats" not in st.session_state:
    st.session_state.threats = 0


st.sidebar.title("PhishGuard AI")

page = st.sidebar.radio(
    "Navigation",
    [
        "Dashboard",
        "URL Detection",
        "Email Detection",
        "About Project"
    ]
)


if page == "Dashboard":

    st.title("PhishGuard AI")

    st.subheader(
        "Intelligent Phishing Detection System"
    )

    st.write(
        "Analyze suspicious websites and emails "
        "using intelligent security techniques."
    )

    st.divider()

    col1, col2, col3 = st.columns(3)

    col1.metric(
        "URLs Analyzed",
        st.session_state.url_scans
    )

    col2.metric(
        "Emails Analyzed",
        st.session_state.email_scans
    )

    col3.metric(
        "Potential Threats",
        st.session_state.threats
    )

    st.divider()

    st.info("Welcome to PhishGuard AI.")

    st.write(
        "Select a detection module from the navigation menu."
    )


elif page == "URL Detection":

    st.title("Website URL Detection")

    url = st.text_input(
        "Enter website URL",
        placeholder="https://example.com"
    )

    if st.button("Analyze Website"):

        if not url.strip():

            st.warning("Please enter a URL.")

        else:

            score, result, reasons = analyze_url(url.strip())

            if result == "Invalid URL":

                st.error("Please enter a valid website address.")

            else:

                st.session_state.url_scans += 1

                if score >= 30:
                    st.session_state.threats += 1

                st.subheader("Analysis Result")

                st.metric(
                    "Risk Score",
                    str(score) + "/100"
                )

                st.progress(score)

                if score >= 60:
                    st.error(result)

                elif score >= 30:
                    st.warning(result)

                else:
                    st.success(result)

                st.write("Detection Details:")

                if reasons:
                    for reason in reasons:
                        st.write("-", reason)
                else:
                    st.write(
                        "No suspicious patterns detected."
                    )

                st.caption(
                    "A low risk score does not guarantee website safety."
                )


elif page == "Email Detection":

    st.title("Email Phishing Detection")

    email = st.text_area(
        "Paste email content",
        height=200
    )

    if st.button("Analyze Email"):

        if not email.strip():

            st.warning("Please enter email content.")

        else:

            score, result, reasons = analyze_email(email)

            st.session_state.email_scans += 1

            if score >= 30:
                st.session_state.threats += 1

            st.subheader("Email Analysis Result")

            st.metric(
                "Risk Score",
                str(score) + "/100"
            )

            st.progress(score)

            if score >= 60:
                st.error(result)

            elif score >= 30:
                st.warning(result)

            else:
                st.success(result)

            st.write("Detection Details:")

            if reasons:
                for reason in reasons:
                    st.write("-", reason)
            else:
                st.write(
                    "No suspicious patterns detected."
                )

            st.caption(
                "This is a preliminary text-based screening result."
            )


elif page == "About Project":

    st.title("About PhishGuard AI")

    st.write("""
    PhishGuard AI is a cybersecurity application
    designed to identify potential phishing attempts.

    Main Features:

    1. Website URL Analysis
    2. Email Content Analysis
    3. Risk Score Calculation
    4. Suspicious Pattern Detection
    5. Machine Learning Integration
    """)

    st.info(
        "Developed using Python, Streamlit and Scikit-learn."
    )


st.divider()

st.caption(
    "PhishGuard AI | Intelligent Phishing Detection System"
)
