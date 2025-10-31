import streamlit as st
from analyzer import MessageToneAnalyzer
import matplotlib.pyplot as plt
import pandas as pd
import seaborn as sns

st.set_page_config(page_title="X-TONE Analyzer", layout="wide")

st.markdown(
    """
    <h1 style='text-align:center;color:#4CAF50;'>X-TONE Analyzer</h1>
    
    """,
    unsafe_allow_html=True,
)

text_input = st.text_area("PUT X COMMENT :", height=100)


def plot_tone_distribution(results):
    df = pd.DataFrame(results)
    plt.figure(figsize=(8, 5))
    sns.barplot(
        x="label",
        y="score",
        data=df,
        palette=["#e56300" if l == "POSITIVE" else "#FF0000" for l in df["label"]],
    )


if st.button("Analyze"):
    analyzer = MessageToneAnalyzer()
    messages = [t for t in text_input.split("\n") if t.strip()]
    if messages:
        results = analyzer.analyze(messages)
        df_results = pd.DataFrame(results)

        dominant = df_results.loc[df_results["score"].idxmax()]
        tone = dominant["label"].upper()

        if tone == "NEGATIVE":
            color = "background-color: #ffcccc;"

        elif tone == "POSITIVE":
            color = "background-color: #ccffcc;"

        else:
            color = "background-color: #f0f0f0;"

        def highlight_all(_):
            return [color] * len(df_results.columns)

        styled_df = df_results.style.apply(highlight_all, axis=1)

        st.subheader("Result")
        st.dataframe(styled_df)

    else:
        st.warning("Put X comment")
