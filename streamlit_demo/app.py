import streamlit as st
import pandas as pd

st.title('Streamlit Dashboard Demo')
data = pd.DataFrame({
    'Category': ['A', 'B', 'C'],
    'Value': [10, 20, 30]
})
st.bar_chart(data.set_index('Category'))
st.write('Simple dashboard with Streamlit.')
