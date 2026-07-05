import streamlit as st


def start_card(title, icon=""):
    """
    Start a reusable dashboard card.
    """

    st.markdown(
        f"""
        <div class="dashboard-card">
            <h4>{icon} {title}</h4>
        """,
        unsafe_allow_html=True
    )


def end_card():
    """
    Close the dashboard card.
    """

    st.markdown(
        """
        </div>
        """,
        unsafe_allow_html=True
    )