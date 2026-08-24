import streamlit as st
from model import diagnose


# ==========================================
# PAGE CONFIGURATION
# ==========================================

st.set_page_config(
    page_title="Network Fault Diagnosis",
    page_icon="🌐",
    layout="wide"
)


# ==========================================
# CUSTOM CSS
# ==========================================

st.markdown("""
<style>

.main-title {
    font-size: 42px;
    font-weight: 700;
    margin-bottom: 5px;
}

.subtitle {
    font-size: 18px;
    color: #666;
    margin-bottom: 30px;
}

.result-card {
    padding: 20px;
    border-radius: 12px;
    border: 1px solid #ddd;
    background-color: #fafafa;
}

.section-title {
    font-size: 25px;
    font-weight: 600;
    margin-top: 25px;
}

.footer {
    text-align: center;
    color: #777;
    margin-top: 50px;
    padding: 20px;
    border-top: 1px solid #ddd;
}

</style>
""", unsafe_allow_html=True)


# ==========================================
# HEADER
# ==========================================

st.markdown(
    '<div class="main-title">🌐 Network Fault Diagnosis System</div>',
    unsafe_allow_html=True
)

st.markdown(
    '<div class="subtitle">'
    'AI-assisted network troubleshooting using case similarity analysis.'
    '</div>',
    unsafe_allow_html=True
)


# ==========================================
# SIDEBAR
# ==========================================

with st.sidebar:

    st.header("📌 About the Project")

    st.write(
        "This system analyzes a network problem and "
        "finds the most similar troubleshooting case "
        "from the available dataset."
    )

    st.divider()

    st.subheader("🔧 Technologies")

    st.write("• Python")
    st.write("• Pandas")
    st.write("• Scikit-learn")
    st.write("• TF-IDF")
    st.write("• Cosine Similarity")
    st.write("• Streamlit")


# ==========================================
# INPUT SECTION
# ==========================================

st.markdown(
    '<div class="section-title">🔍 Describe Your Network Problem</div>',
    unsafe_allow_html=True
)


# Store selected example problem
if "selected_problem" not in st.session_state:
    st.session_state.selected_problem = ""


# Text box
user_problem = st.text_area(
    "Enter the symptoms, topology information, or command output:",
    value=st.session_state.selected_problem,
    placeholder=(
        "Example:\n"
        "PC1 can ping 8.8.8.8 but cannot open google.com"
    ),
    height=150
)


# ==========================================
# EXAMPLE PROBLEMS
# ==========================================

st.write("### 💡 Example Problems")

example_col1, example_col2, example_col3 = st.columns(3)


with example_col1:

    if st.button("🌐 DNS Problem"):

        st.session_state.selected_problem = (
            "PC1 can ping 8.8.8.8 "
            "but cannot open google.com"
        )

        st.rerun()


with example_col2:

    if st.button("📡 DHCP Problem"):

        st.session_state.selected_problem = (
            "PC2 received a 169.254.x.x "
            "APIPA address and cannot get an IP from DHCP"
        )

        st.rerun()


with example_col3:

    if st.button("🔄 OSPF Problem"):

        st.session_state.selected_problem = (
            "R1 and R2 fail to form "
            "OSPF adjacency"
        )

        st.rerun()


# ==========================================
# DIAGNOSE BUTTON
# ==========================================

st.write("")

diagnose_button = st.button(
    "🔍 Diagnose Network Problem",
    type="primary"
)


# ==========================================
# DIAGNOSIS
# ==========================================

if diagnose_button:

    if not user_problem.strip():

        st.warning(
            "⚠️ Please enter a network problem first."
        )

    else:

        result = diagnose(user_problem)



        if result["similarity"] < 0.10:
            st.warning(
                "⚠️ The input does not strongly match "
                "any known networking case in the dataset."
            )

            st.info(
                "Try describing the network symptom, "
                "device behavior, IP address, protocol, "
                "or command output."
            )
            st.stop()


        # ======================================
        # RESULT HEADER
        # ======================================

        st.divider()

        st.markdown(
            '<div class="section-title">'
            '📊 Diagnosis Result'
            '</div>',
            unsafe_allow_html=True
        )


        # ======================================
        # RESULT METRICS
        # ======================================

        col1, col2, col3 = st.columns(3)

        with col1:

            st.metric(
                "Case ID",
                result["case_id"]
            )

        with col2:

            st.metric(
                "OSI Layer",
                result["osi_layer"]
            )

        with col3:

            st.metric(
                "Severity",
                result["severity"]
            )


        # ======================================
        # FAULT
        # ======================================

        st.markdown(
            '<div class="section-title">'
            '⚠️ Possible Fault'
            '</div>',
            unsafe_allow_html=True
        )

        st.error(
            result["fault"]
        )


        # ======================================
        # NETWORKING CONCEPT
        # ======================================

        st.markdown(
            '<div class="section-title">'
            '🧠 Networking Concept'
            '</div>',
            unsafe_allow_html=True
        )

        st.success(
            result["concept"]
        )


        # ======================================
        # SIMILARITY SCORE
        # ======================================

        st.markdown(
            '<div class="section-title">'
            '📈 Similarity Score'
            '</div>',
            unsafe_allow_html=True
        )

        similarity = result["final_score"] * 100

        st.progress(
            min(int(similarity), 100)
        )

        st.write(
            f"Matched similarity: **{similarity:.2f}%**"
        )


        # ======================================
        # TROUBLESHOOTING
        # ======================================

        st.markdown(
            '<div class="section-title">'
            '🔧 Recommended Troubleshooting Steps'
            '</div>',
            unsafe_allow_html=True
        )

        for number, step in enumerate(
            result["recommendation"],
            start=1
        ):

            st.write(
                f"**{number}.** {step}"
            )




        # ======================================
        # MATCHED CASE DETAILS
        # ======================================

        st.markdown(
            '<div class="section-title">'
            '📋 Matched Case Details'
            '</div>',
            unsafe_allow_html=True
        )

        with st.expander("View original case information"):
            st.write("### Original Symptom")

            st.write(result["symptom"])

            st.write("### Topology Information")

            st.write(result["topology"])

            st.write("### Command / Show Output")

            st.code(result["show_outputs"])
        # ======================================
        # EXPLANATION
        # ======================================

        st.markdown(
            '<div class="section-title">'
            '💡 How the Diagnosis Was Made'
            '</div>',
            unsafe_allow_html=True
        )

        st.info(
            "The system converted your problem and the "
            "stored network cases into TF-IDF vectors. "
            "Cosine similarity was then used to find "
            "the most similar case. Networking concept "
            "matching was also used to improve the final score."
        )

# ==========================================
# EVALUATION SUMMARY
# ==========================================

st.divider()

st.markdown(
    '<div class="section-title">📊 System Evaluation</div>',
    unsafe_allow_html=True
)

eval_col1, eval_col2, eval_col3 = st.columns(3)

with eval_col1:
    st.metric(
        "Total Test Cases",
        "30"
    )

with eval_col2:
    st.metric(
        "Correct Matches",
        "11"
    )

with eval_col3:
    st.metric(
        "Incorrect Matches",
        "19"
    )


st.write("### Concept Matching Accuracy")

st.progress(
    int(36.67)
)

st.write(
    "**36.67%** leave-one-out concept matching accuracy"
)


st.info(
    "Evaluation uses the existing 30 networking cases. "
    "Each case is compared against the other cases, "
    "so the test case itself is excluded from matching."
)
# ==========================================
# FOOTER
# ==========================================

st.markdown(
    '<div class="footer">'
    'Network Fault Diagnosis System | '
    'Python + Scikit-learn + Streamlit'
    '</div>',
    unsafe_allow_html=True
)