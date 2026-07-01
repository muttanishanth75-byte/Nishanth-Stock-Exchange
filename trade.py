import streamlit as st
import yfinance as yf
import pandas as pd
import matplotlib.pyplot as plt

# 1. Page Configuration
st.set_page_config(
    page_title="Nishanth Stock Exchange",
    page_icon="⚡",
    layout="wide"
)

# 2. Premium Dark-Mode UI CSS Styling
st.markdown("""
    <style>
    /* Main App Background Override */
    .stApp {
        background-color: #0B0F19;
        color: #F1F5F9;
        font-family: 'Inter', sans-serif;
    }
    
    /* Input field design */
    .stTextInput>div>div>input {
        background-color: #111827 !important;
        color: #F3F4F6 !important;
        border: 2px solid #1F2937 !important;
        border-radius: 10px;
        padding: 10px 15px;
        font-size: 16px;
    }
    .stTextInput>div>div>input:focus {
        border-color: #06B6D4 !important;
    }
    
    /* Custom Sidebar styling */
    section[data-testid="stSidebar"] {
        background-color: #0F172A !important;
        border-right: 1px solid #1F2937;
    }
    
    /* Metrics display boxes */
    .metric-box {
        background-color: #111827;
        border: 1px solid #1F2937;
        padding: 20px;
        border-radius: 12px;
        text-align: center;
        box-shadow: 0 4px 15px rgba(0,0,0,0.2);
    }
    </style>
    """, unsafe_allow_html=True)

# 3. Sidebar Inputs & Navigation Layout
with st.sidebar:
    st.markdown("<h2 style='color: #06B6D4;'>⚙️ Core Engine</h2>", unsafe_allow_html=True)
    st.markdown("<p style='color: #9CA3AF; font-size: 13px;'>💡 <strong>Tip for Indian Stocks:</strong> Append <code>.NS</code> to symbols (e.g., <code>LT.NS</code>, <code>TCS.NS</code>, <code>SBIN.NS</code>).</p>", unsafe_allow_html=True)
    st.divider()
    
    # Global User Input Search Controller
    ticker_input = st.text_input("Stock Ticker Symbol", value="LT.NS").upper()
    
    # Dynamic Math Window Tweak Slider
    sma_window = st.slider("Moving Average Window (Days)", min_value=5, max_value=100, value=20)
    
    st.divider()
    st.markdown("""
        <div style='text-align: center; color: #6B7280; font-size: 12px;'>
            EXCHANGE FOUNDER & ARCHITECT<br>
            <strong style='color: #06B6D4;'>Mutta Nishanth</strong>
        </div>
    """, unsafe_allow_html=True)

# 4. Main App Layout Header
st.markdown("<h1 style='font-size: 38px; margin-bottom: 0;'>⚡ Nishanth Stock Exchange</h1>", unsafe_allow_html=True)
st.markdown("<p style='color: #9CA3AF; font-size: 15px;'>Real-time financial analysis terminal tracking full raw historical asset metrics.</p>", unsafe_allow_html=True)
st.markdown("<br>", unsafe_allow_html=True)

# 5. Data Fetching Engine
@st.cache_data(ttl=3600)
def load_market_data(symbol):
    # FORCE multi_level_index=False to prevent multi-level structural column crashes
    data = yf.download(symbol, start='2025-01-01', end='2026-07-01', multi_level_index=False)
    return data

with st.spinner("📥 Fetching raw data streams from global market indices..."):
    df = load_market_data(ticker_input)

if df.empty:
    st.error(f"❌ Ticker validation error for '{ticker_input}'. Make sure to add '.NS' if it is an Indian stock listed on the NSE (e.g., LT.NS)!")
else:
    # Safely handle columns if any legacy multi-index layers remain
    if isinstance(df.columns, pd.MultiIndex):
        df.columns = df.columns.get_level_values(0)
        
    # --- CORE MATH CALCULATIONS HAPPEN HERE FIRST ---
    # 1. Calculate the algorithmic moving average trendline
    df['SMA'] = df['Close'].rolling(window=sma_window).mean()
    
    # 2. Extract specific numbers for top KPI scorecard blocks
    latest_close = float(df['Close'].iloc[-1])
    previous_close = float(df['Close'].iloc[-2])
    price_change = latest_close - previous_close
    pct_change = (price_change / previous_close) * 100

    # 6. Render Top Key Performance Indicators (Metrics)
    col1, col2, col3 = st.columns(3)
    with col1:
        st.markdown(f"""
            <div class="metric-box">
                <p style="color: #9CA3AF; margin:0; font-size:14px;">Current Market Close</p>
                <h2 style="color: #F1F5F9; margin:5px 0 0 0; font-size:28px;">{latest_close:.2f}</h2>
            </div>
        """, unsafe_allow_html=True)
    with col2:
        color = "#10B981" if price_change >= 0 else "#EF4444"
        sign = "+" if price_change >= 0 else ""
        st.markdown(f"""
            <div class="metric-box">
                <p style="color: #9CA3AF; margin:0; font-size:14px;">Net Change Value</p>
                <h2 style="color: {color}; margin:5px 0 0 0; font-size:28px;">{sign}{price_change:.2f}</h2>
            </div>
        """, unsafe_allow_html=True)
    with col3:
        color = "#10B981" if price_change >= 0 else "#EF4444"
        sign = "+" if price_change >= 0 else ""
        st.markdown(f"""
            <div class="metric-box">
                <p style="color: #9CA3AF; margin:0; font-size:14px;">Percentage Performance</p>
                <h2 style="color: {color}; margin:5px 0 0 0; font-size:28px;">{sign}{pct_change:.2f}%</h2>
            </div>
        """, unsafe_allow_html=True)

    st.markdown("<br>", unsafe_allow_html=True)

    # 7. Split Main Layout Area Into Side-by-Side View
    col_chart, col_table = st.columns([1.2, 1], gap="medium")

    with col_chart:
        st.markdown("<h3 style='font-size: 18px; margin-bottom: 10px; color: #06B6D4;'>📈 Technical Trend Visualization</h3>", unsafe_allow_html=True)
        
        # Initialize canvas figure properties
        fig, ax = plt.subplots(figsize=(10, 6.5))
        fig.patch.set_facecolor('#0B0F19') 
        ax.set_facecolor('#111827')       
        
        # Plot real stock values against calculated SMA filters
        ax.plot(df.index, df['Close'], label='Market Value (Close)', color='#06B6D4', linewidth=2)
        ax.plot(df.index, df['SMA'], label=f'{sma_window}-Day SMA', color='#10B981', linestyle='--', linewidth=1.5)
        
        # Axis label customizations
        ax.set_xlabel("Timeline Date", color='#9CA3AF', fontsize=10)
        ax.set_ylabel("Price Metrics", color='#9CA3AF', fontsize=10)
        ax.tick_params(colors='#9CA3AF', labelsize=9)
        ax.grid(True, linestyle=':', alpha=0.2, color='#9CA3AF')
        ax.legend(facecolor='#1F2937', edgecolor='#374151', labelcolor='#F1F5F9', loc='upper left')
        
        plt.tight_layout()
        st.pyplot(fig)

    with col_table:
        st.markdown("<h3 style='font-size: 18px; margin-bottom: 10px; color: #06B6D4;'>📊 Raw Market Metrics (A to Z)</h3>", unsafe_allow_html=True)
        
        # Create unique text rendering copy array
        display_df = df.copy()
        display_df.index = display_df.index.strftime('%Y-%m-%d')
        display_df = display_df.sort_index(ascending=False)
        
        # Check and load dynamically existing columns only to completely bypass index crashes
        available_cols = [col for col in ['Open', 'High', 'Low', 'Close', 'Volume'] if col in display_df.columns]
        if 'SMA' in display_df.columns:
            available_cols.append('SMA')

        # Safely feed array slice directly down to interactive data matrix display
        st.dataframe(
            display_df[available_cols],
            use_container_width=True,
            height=430
        )