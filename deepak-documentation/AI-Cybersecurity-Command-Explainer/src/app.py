import streamlit as st
from src.validator import validate_command
from src.parser import parse_command
from src.command_service import get_command_explanation

st.set_page_config(
    page_title="AI Cybersecurity Command Explainer",
    page_icon="🛡️",
    layout="wide"
)

# ---------------- Sidebar ----------------

with st.sidebar:
    st.title("🛡️ AI Explainer")
    st.markdown("---")
    st.write("### Supported Workflow")
    st.success("✔ Validate Command")
    st.success("✔ Parse Command")
    st.success("✔ Local Knowledge Base")
    st.success("✔ Gemini AI Fallback")

    st.markdown("---")

    st.write("### Example Commands")

    st.code("nmap -A scanme.nmap.org")
    st.code("ssh user@192.168.1.10")
    st.code("hydra -L users.txt")

# ---------------- Main ----------------

st.title("🛡️ AI Cybersecurity Command Explainer")

st.write(
    """
Explain cybersecurity commands using a built-in knowledge base
and Gemini AI.
"""
)

command = st.text_input(
    "Enter Command",
    placeholder="Example: nmap -A scanme.nmap.org"
)

if st.button("Explain Command"):

    valid, message = validate_command(command)

    if not valid:
        st.error(message)

    else:

        with st.spinner("Analyzing command..."):

            parsed = parse_command(command)

            result = get_command_explanation(parsed)

        st.success(message)

        col1, col2 = st.columns(2)

        with col1:

            st.subheader("Parsed Command")

            st.json(parsed)

        with col2:

            st.subheader("Source")

            st.info(result["source"])

        st.markdown("---")
        info = result["data"]

        with st.expander("📖 Description", expanded=True):
            st.write(info["description"])


        with st.expander("🧾 Syntax"):
            st.code(info["syntax"])


        if "flags" in info:

            with st.expander("🚩 Flag Analysis"):

                for flag, explanation in info["flags"].items():

                    st.write(f"**{flag}**")
                    st.write(explanation)


        with st.expander("📊 Expected Output"):
            st.write(info["expected_output"])


        with st.expander("⚠️ Security Implications"):
            st.write(info["security_implications"])


        with st.expander("🎯 MITRE ATT&CK"):
            st.write(
                f"{info['mitre']['tactic']} ({info['mitre']['technique']})"
            )


        with st.expander("🛡️ Defensive Guidance"):
            for item in info["defensive_guidance"]:
                st.write("•", item)


        with st.expander("✅ Best Practices"):
            for item in info["best_practices"]:
                st.write("•", item)