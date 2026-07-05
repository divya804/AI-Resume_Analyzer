import streamlit as st
from streamlit_option_menu import option_menu
import plotly.graph_objects as go
import plotly.graph_objects as go

if "jd_text" not in st.session_state:
    st.session_state.jd_text = ""

if "jd_analyzed" not in st.session_state:
    st.session_state.jd_analyzed = False
    
def show_dashboard(
        score,
        section_scores,
        uploaded_file,
        pages,
        size
):

    st.set_page_config(layout="wide")

    # ==========================================================
    # HEADER
    # ==========================================================

    st.markdown(
        """
        <div class='glass-card'>
            <h1 style='margin-bottom:5px;'>📊 ATS Analysis Dashboard</h1>
            <p style='color:#b6c2d1;'>
                AI Powered Resume Analysis Report
            </p>
        </div>
        """,
        unsafe_allow_html=True
    )

    st.write("")

    # ==========================================================
    # MAIN LAYOUT
    # ==========================================================

    sidebar, main = st.columns(
        [1, 3.5],
        gap="large"
    )

    # ==========================================================
    # SIDEBAR
    # ==========================================================

    with sidebar:

        # st.markdown(
        #     """
        #     <div class='glass-card'>
        #     """,
        #     unsafe_allow_html=True
        # )

     with st.container(border=True):

        st.markdown("## 📄 Resume")

        selected = option_menu(

            menu_title=None,

            options=[
                "Dashboard",
                "Job Description Match"
            ],

            icons=[
                "speedometer2",
                "briefcase"
            ],

            default_index=0,

            styles={

                "container": {
                    "background-color": "#111827",
                    "padding": "0px"
                },

                "icon": {
                    "color": "#60A5FA",
                    "font-size": "18px"
                },

                "nav-link": {
                    "font-size": "16px",
                    "padding": "12px",
                    "margin": "8px 0",
                    "border-radius": "10px"
                },

                "nav-link-selected": {
                    "background-color": "#2563EB"
                }

            }

        )

        st.divider()

        st.markdown("### Uploaded Resume")

        st.success(uploaded_file.name)

        st.write("")

        st.write(f"**Pages :** {pages}")

        st.write(f"**Size :** {size} KB")

        st.write("")

        if st.button(
            "🔄 Replace Resume",
            use_container_width=True
        ):

            st.session_state.resume = None
            st.session_state.show_dashboard = False
            st.rerun()

        st.button(
            "🚀 Analyze Resume",
            use_container_width=True,
            type="primary"
        )

        st.markdown(
            """
            </div>
            """,
            unsafe_allow_html=True
        )

    # ==========================================================
    # MAIN DASHBOARD
    # ==========================================================

    with main:

        if selected == "Dashboard":

            # ============================================
            # ROW 1
            # ============================================

            left, right = st.columns(
                [1, 2],
                gap="large"
            )
            with left:

                with st.container(border=True):

                    st.subheader("🎯 ATS Score")

                    # Color according to score
                    if score >= 80:
                        gauge_color = "#22C55E"
                        status = "Excellent Resume"
                        status_type = "success"

                    elif score >= 60:
                        gauge_color = "#F59E0B"
                        status = "Good Resume"
                        status_type = "warning"

                    else:
                        gauge_color = "#EF4444"
                        status = "Needs Improvement"
                        status_type = "error"

                    fig = go.Figure(
                        go.Indicator(

                            mode="gauge+number",

                            value=score,

                            number={
                                "suffix": "%",
                                "font": {
                                    "size": 42,
                                    "color": "white"
                                }
                            },

                            gauge={

                                "shape": "angular",

                                "axis": {
                                    "range": [0, 100],
                                    "tickwidth": 0,
                                    "tickcolor": "white"
                                },

                                "bar": {
                                    "color": gauge_color,
                                    "thickness": 0.30
                                },

                                "bgcolor": "#1F2937",

                                "borderwidth": 0,

                                "steps": [
                                    {
                                        "range": [0, 100],
                                        "color": "#111827"
                                    }
                                ]
                            }
                        )
                    )

                    fig.update_layout(

                        height=275,

                        margin=dict(
                            l=20,
                            r=20,
                            t=20,
                            b=20
                        ),

                        paper_bgcolor="rgba(0,0,0,0)",

                        plot_bgcolor="rgba(0,0,0,0)",

                        font=dict(
                            color="white"
                        )

                    )

                    st.plotly_chart(
                        fig,
                        use_container_width=True,
                        config={
                            "displayModeBar": False
                        }
                    )

                    if status_type == "success":
                        st.success(status)

                    elif status_type == "warning":
                        st.warning(status)

                    else:
                        st.error(status)

            with right:

                with st.container(border=True):

                    st.subheader("📈 Section Analysis")

                    st.write("")

                    colors = {
                        "Skills": "#22C55E",
                        "Education": "#3B82F6",
                        "Projects": "#A855F7",
                        "Experience": "#F59E0B",
                        "Certifications": "#06B6D4",
                        "Achievements": "#EF4444"
                    }

                    for section, value in section_scores.items():

                        name_col, bar_col, per_col = st.columns([2, 6, 1])

                        with name_col:
                            st.markdown(
                                f"<p style='margin-top:0px;font-weight:600;'>{section}</p>",
                                unsafe_allow_html=True
                            )

                        with bar_col:
                            st.progress(value / 100)

                        with per_col:
                            st.markdown(
                                f"<p style='margin-top:0px;text-align:right;font-weight:600;'>{value}%</p>",
                                unsafe_allow_html=True
                            )

                        st.write("")

            # ============================================
            # ROW 2
            # ============================================

            left, right = st.columns(
                2,
                gap="large"
            )

            with left:

                with st.container(border=True):

                    st.subheader("💡 Suggestions")

                    st.write("")

                    suggestions = [
                        ("🟢", "Good Resume Structure"),
                        ("🟡", "Add Certifications"),
                        ("🔵", "Improve Project Description"),
                        ("🟠", "Include More Technical Skills"),
                        ("🔴", "Add Achievements Section")
                    ]

                    for icon, text in suggestions:

                        st.markdown(
                            f"""
                            <div style="
                                background:#111827;
                                padding:12px 16px;
                                border-radius:12px;
                                margin-bottom:10px;
                                border:1px solid rgba(255,255,255,0.08);
                            ">
                                <span style="font-size:18px;">{icon}</span>
                                <span style="margin-left:10px;
                                            font-size:15px;
                                            font-weight:500;">
                                    {text}
                                </span>
                            </div>
                            """,
                            unsafe_allow_html=True
                        )

            with right:

                with st.container(border=True):

                    st.subheader("📄 Resume Information")

                    st.write("")

                    info = {
                        "📄 File Name": uploaded_file.name,
                        "📑 Pages": pages,
                        "📦 Size": f"{size} KB",
                        "📝 Format": "PDF",
                        "📅 Status": "Uploaded"
                    }

                    for key, value in info.items():

                        st.markdown(
                            f"""
                            <div style="
                                display:flex;
                                justify-content:space-between;
                                align-items:center;
                                padding:19px 0;
                                border-bottom:1px solid rgba(255,255,255,0.08);
                            ">
                                <span style="font-weight:600;">{key}</span>
                                <span>{value}</span>
                            </div>
                            """,
                            unsafe_allow_html=True
                        )

            # ============================================
            # ROW 3
            # ============================================

            with st.container(border=True):

                st.subheader("💼 Suitable Job Roles")

                st.write("")

                roles = [
                    "Python Developer",
                    "Django Developer",
                    "Backend Developer",
                    "Full Stack Developer",
                    "Software Engineer",
                    "Web Developer"
                ]

                cols = st.columns(3)

                for i, role in enumerate(roles):

                    with cols[i % 3]:

                        st.markdown(
                            f"""
                            <div style="
                                background:#111827;
                                border:1px solid rgba(255,255,255,0.08);
                                border-radius:14px;
                                padding:12px;
                                text-align:center;
                                margin-bottom:12px;
                                font-weight:600;
                            ">
                                💼 {role}
                            </div>
                            """,
                            unsafe_allow_html=True
                        )

        # ==========================================================
        # JOB DESCRIPTION MATCH PAGE
        # ==========================================================

        else:

            # ==========================================
            # PAGE HEADER
            # ==========================================

            with st.container(border=True):

                st.subheader("💼 Job Description Match")

                st.caption(
                    "Compare your resume with a Job Description and identify missing skills."
                )

            st.write("")

            # ==========================================
            # JOB DESCRIPTION INPUT
            # ==========================================

            with st.container(border=True):

                jd = st.text_area(
                            "📋 Paste Job Description",
                            height=300,
                            placeholder="Paste the complete Job Description here...",
                            key="jd_text"
                )
                st.write("")

                if st.button(
                    "🔍 Analyze Match",
                    use_container_width=True,
                    type="primary"
                ):
                    st.session_state.jd_analyzed = True

            st.write("")

            # ==========================================
            # RESULT SECTION
            # ==========================================

            if st.session_state.jd_analyzed:

                left, right = st.columns([1,1], gap="large")

                # -----------------------------
                # MATCH SCORE
                # -----------------------------

                with left:

                    with st.container(border=True):

                        st.subheader("🎯 Match Score")

                        st.write("")

                        

                        match_score = 0

                        fig = go.Figure(go.Indicator(
                            mode="gauge+number",
                            value=match_score,
                            number={"suffix": "%", "font": {"size": 40, "color": "white"}},
                            gauge={
                                "axis": {
                                    "range": [0, 100],
                                    "tickwidth": 1,
                                    "tickcolor": "white"
                                },
                                "bar": {
                                    "color": "#4ADE80",
                                    "thickness": 0.35
                                },
                                "bgcolor": "#1E293B",
                                "borderwidth": 0,
                                "steps": [
                                    {"range": [0, 100], "color": "#334155"}
                                ]
                            }
                        ))

                        fig.update_layout(
                            height=250,
                            margin=dict(l=10, r=10, t=10, b=10),
                            paper_bgcolor="rgba(0,0,0,0)",
                            plot_bgcolor="rgba(0,0,0,0)",
                            font=dict(color="white")
                        )

                        st.plotly_chart(
                            fig,
                            use_container_width=True,
                            config={"displayModeBar": False}
                        )

                        st.success("Waiting for Analysis")

                # -----------------------------
                # MISSING SKILLS
                # -----------------------------

                with right:

                    with st.container(border=True):

                        st.subheader("❌ Missing Skills")

                        st.write("")

                        skills = [
                            "Docker",
                            "AWS",
                            "Kubernetes",
                            "Git"
                        ]

                        cols = st.columns(2)

                        for i, skill in enumerate(skills):

                            with cols[i % 2]:

                                st.markdown(
                                    f"""
                                    <div style="
                                        background:#111827;
                                        border:1px solid rgba(255,255,255,0.08);
                                        border-radius:12px;
                                        padding:10px;
                                        text-align:center;
                                        margin-bottom:12px;
                                        font-weight:600;
                                        color:#F87171;
                                    ">
                                        ❌ {skill}
                                    </div>
                                    """,
                                    unsafe_allow_html=True
                                )

                st.write("")

                # -----------------------------
                # SUGGESTIONS
                # -----------------------------

                with st.container(border=True):

                    st.subheader("💡 Suggestions")

                    suggestions = [
                        "Add Docker experience.",
                        "Mention AWS or Cloud technologies.",
                        "Highlight relevant projects.",
                        "Use more JD keywords.",
                        "Quantify your achievements."
                    ]

                    for suggestion in suggestions:

                        st.markdown(
                            f"""
                            <div style="
                                background:#111827;
                                border-left:4px solid #3B82F6;
                                border-radius:10px;
                                padding:12px 15px;
                                margin-bottom:12px;
                                color:white;
                            ">
                                💡 {suggestion}
                            </div>
                            """,
                            unsafe_allow_html=True
                        )