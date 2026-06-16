import streamlit as st
import plotly.graph_objects as go

from analyzer import analyze_code
from scorer import calculate_score
from reviewer import generate_review


st.set_page_config(
    page_title="AI Code Reviewer",
    layout="wide"
)

st.title(
    "🧠 AI Code Reviewer"
)

st.info(
"""
Analyze Python Code
• Complexity
• Security
• Suggestions
• Report Export
"""
)

code = st.text_area(
    "💻 Paste Python Code",
    height=300
)

st.subheader(
    "📄 Code Preview"
)

st.code(
    code,
    language="python"
)

if st.button(
    "🚀 Review Code"
):

    if not code:

        st.warning(
            "Paste code"
        )

    else:

        result = analyze_code(code)

        if "error" in result:

            st.error(
                "Syntax Error"
            )

        else:

            score = calculate_score(
                result
            )

            review = generate_review(
                result,
                score
            )

            if score >= 90:
                grade = "A+"

            elif score >= 80:
                grade = "A"

            elif score >= 70:
                grade = "B"

            elif score >= 60:
                grade = "C"

            else:
                grade = "D"

            st.progress(
                score
            )

            c1,c2,c3,c4 = st.columns(4)

            c1.metric(
                "🏆 Score",
                score
            )

            c2.metric(
                "🏅 Grade",
                grade
            )

            c3.metric(
                "🧩 Functions",
                result["functions"]
            )

            c4.metric(
                "⚡ Complexity",
                result["complexity"]
            )

            st.divider()

            st.subheader(
                "📊 Radar"
            )

            fig = go.Figure()

            fig.add_trace(
                go.Scatterpolar(
                    r=[
                        score,
                        100-score,
                        result["complexity"]*10,
                        100-len(
                            result["warnings"]
                        )*20
                    ],
                    theta=[
                        "Quality",
                        "Maintainability",
                        "Complexity",
                        "Security"
                    ],
                    fill="toself"
                )
            )

            st.plotly_chart(
                fig,
                use_container_width=True
            )

            st.subheader(
                "📦 Features"
            )

            st.json(
                result
            )

            st.subheader(
                "✨ Suggestions"
            )

            for i in review:

                st.success(
                    i
                )

            explain = f"""
Score: {score}

Complexity:
{result['complexity']}

Functions:
{result['functions']}
"""

            st.download_button(
                "📥 Download Report",
                explain,
                "report.txt"
            )

            if score > 90:

                st.balloons()

st.divider()

st.caption(
    "Built using Python • AST • Streamlit"
)