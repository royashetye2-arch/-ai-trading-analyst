import streamlit as st

st.title("AI Trading Analyst")

st.subheader("NIFTY & SENSEX")

bias = st.selectbox(
    "Market Bias",
    ["Bullish", "Bearish", "Sideways"]
)

if bias == "Bullish":
    st.success("Watch for BUY CE setups")

elif bias == "Bearish":
    st.error("Watch for BUY PE setups")

else:
    st.warning("WAIT - No clear trend")
