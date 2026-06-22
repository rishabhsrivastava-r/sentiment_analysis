import streamlit as st
import pandas as pd
from sentiment_analyzer import analyze_sentiment

st.title("Customer Review Sentiment Analyzer")

option = st.sidebar.selectbox(
    "Choose Option",
    ["Single Review Analysis", "Upload CSV Reviews"]
)

if option == "Single Review Analysis":

    review = st.text_area("Enter Customer Review")

    if st.button("Analyze Sentiment"):
        # sentiment analysis code here
        result = analyze_sentiment(review)
        st.subheader("sentiment Result")
        if result == "Positive":
            st.success("The review is Positive")
        elif result == "Negative":
            st.error("The review is Negative")
        else:
            st.warning("The review is Neutral")
            if option == "Upload CSV Reviews":
                file = st.file_uploader("Upload CSV file")
                if file:
                    df = pd.read_csv(file)
                    sentiments=[]

                    for review in df["review"]:
                        sentiment = analyze_sentiment(review)
                        sentiments.append(sentiment)

                        df["sentiment"] = sentiments
                        st.write(df)
                                       
                