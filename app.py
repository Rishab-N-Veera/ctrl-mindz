# ==========================================
# IMPORTS
# ==========================================

import streamlit as st
import pandas as pd
import plotly.express as px

# ==========================================
# PAGE CONFIG
# ==========================================

st.set_page_config(
    page_title="CTRL+MINDZ Wellness Index",
    page_icon="🧠",
    layout="wide"
)

# ==========================================
# APP HEADER
# ==========================================

st.title("🧠 CTRL+MINDZ Wellness Index (CWI)")
st.markdown("### Comprehensive Mental Wellness Assessment")

# ==========================================
# ANSWER OPTIONS
# ==========================================

OPTIONS = [
    "Never",
    "Rarely",
    "Sometimes",
    "Often",
    "Always"
]

# ==========================================
# SCORING
# ==========================================

SCORE_MAP = {
    "Never": 1,
    "Rarely": 2,
    "Sometimes": 3,
    "Often": 4,
    "Always": 5
}

# ==========================================
# POSITIVE QUESTIONS
# Reverse Scored
# ==========================================

POSITIVE_QUESTIONS = [
    11,13,
    16,18,20,
    21,22,25,
    26,28,30,
    31,32,33,34,
    36,37,39,40,
    43,45,
    46,47,48,49,50
]

# ==========================================
# DIMENSIONS
# ==========================================

DIMENSIONS = {
    "Stress & Burnout":[1,2,3,4,5],
    "Anxiety & Overthinking":[6,7,8,9,10],
    "Emotional Wellbeing":[11,12,13,14,15],
    "Self-Esteem & Confidence":[16,17,18,19,20],
    "Relationships":[21,22,23,24,25],
    "Career Satisfaction":[26,27,28,29,30],
    "Physical Wellness":[31,32,33,34,35],
    "Purpose & Meaning":[36,37,38,39,40],
    "Lifestyle & Habits":[41,42,43,44,45],
    "Support System":[46,47,48,49,50]
}

# ==========================================
# QUESTIONS
# ==========================================

QUESTIONS = {

1:"I feel mentally exhausted at the end of most days.",
2:"I struggle to disconnect from work or studies.",
3:"I often feel overwhelmed by responsibilities.",
4:"Even after rest, I still feel drained.",
5:"I feel I am constantly catching up.",

6:"I replay conversations in my mind repeatedly.",
7:"I worry excessively about future events.",
8:"I imagine worst-case scenarios frequently.",
9:"My mind races when I try to sleep.",
10:"Small problems often feel bigger than they should.",

11:"I genuinely enjoy my daily life.",
12:"I experience mood swings that affect my day.",
13:"I feel emotionally balanced.",
14:"I frequently feel irritated or frustrated.",
15:"I find it difficult to feel excited about things.",

16:"I am comfortable with who I am.",
17:"I compare myself with others frequently.",
18:"I feel confident in my abilities.",
19:"I worry excessively about others' opinions.",
20:"I feel proud of my accomplishments.",

21:"I have someone I can talk to openly.",
22:"I feel understood by people close to me.",
23:"Relationship conflicts affect me deeply.",
24:"I often feel lonely despite being around people.",
25:"I feel emotionally connected to family or friends.",

26:"My work/studies give me a sense of purpose.",
27:"I fear failure more than I enjoy success.",
28:"I feel valued in my workplace/school.",
29:"I frequently think about quitting.",
30:"My workload feels manageable.",

31:"I sleep 7–8 hours consistently.",
32:"My sleep quality is good.",
33:"I exercise at least 3 times a week.",
34:"I wake up feeling refreshed.",
35:"I experience frequent headaches, fatigue or body tension.",

36:"I know what matters most to me.",
37:"I feel my life is moving in the right direction.",
38:"I often feel stuck.",
39:"I have goals that excite me.",
40:"My daily activities align with my values.",

41:"I spend excessive time on social media.",
42:"I check notifications compulsively.",
43:"I can comfortably spend time alone without screens.",
44:"I feel anxious when disconnected from my phone.",
45:"Technology improves more of my life than it harms.",

46:"I recover quickly from setbacks.",
47:"I seek help when needed.",
48:"I believe challenges help me grow.",
49:"I can manage stress in healthy ways.",
50:"I feel hopeful about the future."

}

# ==========================================
# SESSION STATE
# ==========================================

if "batch" not in st.session_state:
    st.session_state.batch = 1

if "responses" not in st.session_state:
    st.session_state.responses = {}

# ==========================================
# PROGRESS BAR
# ==========================================

progress = st.session_state.batch / 5
st.progress(progress)

st.write(f"Batch {st.session_state.batch} of 5")

# ==========================================
# DISPLAY QUESTIONS
# ==========================================

start_q = ((st.session_state.batch - 1) * 10) + 1
end_q = start_q + 9

for q in range(start_q, end_q + 1):

    st.session_state.responses[q] = st.radio(
        f"Q{q}. {QUESTIONS[q]}",
        OPTIONS,
        key=f"question_{q}"
    )

# ==========================================
# NAVIGATION
# ==========================================

col1, col2 = st.columns(2)

with col1:
    if st.session_state.batch > 1:
        if st.button("⬅ Previous"):
            st.session_state.batch -= 1
            st.rerun()

with col2:
    if st.session_state.batch < 5:
        if st.button("Next ➡"):
            st.session_state.batch += 1
            st.rerun()

# ==========================================
# RESULTS
# ==========================================

if st.session_state.batch == 5:

    st.divider()

    if st.button("Calculate Wellness Index"):

        total_score = 0

        dimension_scores = {}

        for dimension, questions in DIMENSIONS.items():

            dim_score = 0

            for q in questions:

                answer = st.session_state.responses[q]

                score = SCORE_MAP[answer]

                if q in POSITIVE_QUESTIONS:
                    score = 6 - score

                dim_score += score
                total_score += score

            dimension_scores[dimension] = round(
                (dim_score / 25) * 100,
                1
            )

        wellness_index = round(
            (total_score / 250) * 100,
            2
        )

        # ==============================
        # INTERPRETATION
        # ==============================

        if wellness_index >= 85:
            status = "🟢 Thriving"

        elif wellness_index >= 70:
            status = "🟡 Healthy"

        elif wellness_index >= 55:
            status = "🟠 Needs Attention"

        elif wellness_index >= 40:
            status = "🔴 At Risk"

        else:
            status = "🚨 High Risk"

        st.success(
            f"CTRL+MINDZ Wellness Index = {wellness_index}%"
        )

        st.subheader(status)

        # ==============================
        # DIMENSION TABLE
        # ==============================

        df = pd.DataFrame(
            dimension_scores.items(),
            columns=["Dimension","Score"]
        )

        st.dataframe(
            df,
            use_container_width=True
        )

        # ==============================
        # CHART
        # ==============================

        fig = px.bar(
            df,
            x="Dimension",
            y="Score",
            title="Wellness Dimensions"
        )

        st.plotly_chart(
            fig,
            use_container_width=True
        )

        # ==============================
        # RECOMMENDATIONS
        # ==============================

        st.subheader("Recommendations")

        for dimension, score in dimension_scores.items():

            if score < 60:

                if dimension == "Anxiety & Overthinking":
                    st.warning(
                        f"{dimension}: Pillar 1 Gamification"
                    )

                elif dimension == "Stress & Burnout":
                    st.warning(
                        f"{dimension}: Pillar 1 + Pillar 2"
                    )

                elif dimension == "Relationships":
                    st.warning(
                        f"{dimension}: Pillar 2"
                    )

                elif dimension == "Career Satisfaction":
                    st.warning(
                        f"{dimension}: Pillar 2"
                    )

                elif dimension == "Physical Wellness":
                    st.warning(
                        f"{dimension}: Pillar 4"
                    )

                elif dimension == "Lifestyle & Habits":
                    st.warning(
                        f"{dimension}: Pillar 1"
                    )

                elif dimension == "Support System":
                    st.warning(
                        f"{dimension}: Pillar 2"
                    )

        st.divider()

        st.subheader("Overall Summary")

        if wellness_index >= 85:
            st.success("Thriving mental wellness profile.")

        elif wellness_index >= 70:
            st.info("Healthy with room for optimization.")

        elif wellness_index >= 55:
            st.warning("Several wellness areas require attention.")

        elif wellness_index >= 40:
            st.error("At-risk profile. Consider proactive support.")

        else:
            st.error("High-risk profile. Professional guidance may be beneficial.")