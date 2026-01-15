import streamlit as st
import pandas as pd

# 1. Page Setup
st.set_page_config(page_title="Market Analyzer", page_icon="📊")

st.title("📊 Market Analysis Tool")
st.write("Upload your competitor data to generate instant insights.")

# 2. File Uploader
uploaded_file = st.file_uploader("Choose a CSV file", type="csv")

if uploaded_file is not None:
    # Read the data
    df = pd.read_csv(uploaded_file)

    # 3. Show Raw Data
    st.subheader("📋 Raw Data")
    st.dataframe(df.head()) # Shows first 5 rows nicely

    # 4. Data Stats
    st.subheader("📈 Quick Stats")
    # Clean the price column (remove '£' if needed and convert to number)
    # We assume the column is named 'Price (GBP)' and 'Product Name'
    # Adjust these names to match your actual CSV headers!
    if 'Price (GBP)' in df.columns:
        df['Price (GBP)'] = df['Price (GBP)'].astype(str).str.replace('£', '').astype(float)
        
        average_price = df['Price (GBP)'].mean()
        highest_price = df['Price (GBP)'].max()
        
        col1, col2 = st.columns(2)
        col1.metric("Average Price", f"£{average_price:.2f}")
        col2.metric("Highest Price", f"£{highest_price:.2f}")

        # 5. Interactive Bar Chart
        st.subheader("📊 Price Comparison")
        # Let user choose how many items to show
        num_items = st.slider("Number of items to compare", 5, 20, 10)
        
        chart_data = df.nlargest(num_items, 'Price (GBP)')
        st.bar_chart(chart_data.set_index('Product Name')['Price (GBP)'])
    else:
        st.error("CSV must contain 'Price (GBP)' column.")
else:
    st.info("Awaiting CSV file upload...")