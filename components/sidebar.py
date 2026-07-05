import streamlit as st


def show_sidebar(uploaded_file, pages, size):
    """
    Sidebar component for ATS Dashboard.
    Returns the selected page.
    """

    st.markdown("## 📄 AI Resume Analyzer")

    st.markdown("---")

    # Navigation
    page = st.radio(
        "Navigation",
        ["🏠 Dashboard", "💼 Job Description Match"],
        label_visibility="collapsed"
    )

    st.markdown("---")

    st.markdown("### 📤 Resume")

    st.info(uploaded_file.name)

    col1, col2 = st.columns(2)

    with col1:
        st.metric("Pages", pages)

    with col2:
        st.metric("Size", f"{size} KB")

    st.markdown("---")

    replace = st.button(
        "🔄 Replace Resume",
        use_container_width=True
    )

    analyze = st.button(
        "🚀 Analyze Resume",
        use_container_width=True,
        type="primary"
    )

    return page, replace, analyze