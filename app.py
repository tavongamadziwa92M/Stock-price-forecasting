"""Streamlit application for Stock Price Forecasting AI Agent"""

import streamlit as st
import pandas as pd
import plotly.graph_objects as go
import plotly.express as px
from plotly.subplots import make_subplots
from stock_forecast_agent import StockForecastAgent
from datetime import datetime
import time

# Page configuration
st.set_page_config(
    page_title="🤖 Stock Forecasting AI Agent",
    page_icon="📈",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS
st.markdown("""
    <style>
    .main {
        padding-top: 2rem;
    }
    .metric-card {
        background-color: #f0f2f6;
        padding: 1rem;
        border-radius: 0.5rem;
        margin: 0.5rem 0;
    }
    .decision-box {
        padding: 1.5rem;
        border-radius: 0.8rem;
        border-left: 5px solid;
        margin: 1rem 0;
    }
    .decision-buy {
        background-color: #d4edda;
        border-color: #28a745;
    }
    .decision-sell {
        background-color: #f8d7da;
        border-color: #dc3545;
    }
    .decision-hold {
        background-color: #fff3cd;
        border-color: #ffc107;
    }
    .decision-accumulate {
        background-color: #d1ecf1;
        border-color: #17a2b8;
    }
    .reasoning-box {
        background-color: #f8f9fa;
        padding: 1rem;
        border-radius: 0.5rem;
        border-left: 3px solid #6c757d;
        margin: 0.5rem 0;
    }
    </style>
""", unsafe_allow_html=True)

# Sidebar configuration
st.sidebar.title("⚙️ Configuration")
st.sidebar.markdown("---")

ticker = st.sidebar.text_input("Stock Ticker", value="AAPL", help="Enter stock ticker (e.g., AAPL, GOOGL, MSFT)").upper()
days_history = st.sidebar.slider("Historical Data (days)", 30, 730, 365, help="Days of historical data to analyze")
forecast_days = st.sidebar.slider("Forecast Days", 7, 90, 30, help="Number of days to forecast")

st.sidebar.markdown("---")
st.sidebar.markdown("### 🤖 AI Agent Info")
st.sidebar.info("""
**Advanced Forecasting AI Agent**

This AI analyzes multiple factors:
- 📊 Technical indicators
- 📈 Trend strength
- 📉 Volatility analysis
- 🎯 Momentum signals
- 🔮 ML price forecasting

**Decision Making:**
- Generates buy/sell signals
- Provides confidence scores
- Explains reasoning
- Multi-factor analysis

**Data Source:** Yahoo Finance
""")

# Main title
st.title("🤖 Stock Price Forecasting AI Agent")
st.markdown(f"Intelligent analysis and trading recommendations for **{ticker}**")

# Initialize session state
if 'agent' not in st.session_state:
    st.session_state.agent = None
if 'data_loaded' not in st.session_state:
    st.session_state.data_loaded = False
if 'model_trained' not in st.session_state:
    st.session_state.model_trained = False
if 'forecast_df' not in st.session_state:
    st.session_state.forecast_df = None

# Decision styling dictionaries (for use throughout app)
decision_colors = {
    'BUY': 'decision-buy',
    'SELL': 'decision-sell',
    'HOLD': 'decision-hold',
    'ACCUMULATE': 'decision-accumulate',
    'REDUCE': 'decision-sell'
}

decision_emojis = {
    'BUY': '🟢',
    'SELL': '🔴',
    'HOLD': '🟡',
    'ACCUMULATE': '🔵',
    'REDUCE': '🟠'
}

# Load and process data
if st.button("🔄 Load Data & Train Model", key="load_btn", use_container_width=True):
    with st.spinner("Loading historical data..."):
        try:
            agent = StockForecastAgent(ticker=ticker)
            agent.fetch_data(days=days_history)
            agent.calculate_technical_indicators()
            
            st.session_state.agent = agent
            st.session_state.data_loaded = True
            
            with st.spinner("Training forecasting model..."):
                metrics = agent.train_model()
                st.session_state.model_trained = True
            
            st.success("✅ Model trained successfully!")
            st.write("**Training Metrics:**")
            col1, col2, col3 = st.columns(3)
            col1.metric("Train R² Score", f"{metrics['train_r2']:.4f}")
            col2.metric("Test R² Score", f"{metrics['test_r2']:.4f}")
            col3.metric("Model Type", metrics['model_type'])
            
        except Exception as e:
            st.error(f"❌ Error: {str(e)}")
            st.session_state.data_loaded = False

# Display analysis when model is trained
if st.session_state.model_trained and st.session_state.agent:
    agent = st.session_state.agent
    
    # AI AGENT DECISION SECTION
    st.markdown("---")
    st.subheader("🧠 AI Agent Analysis & Recommendation")
    
    # Generate recommendations
    recommendations = agent.get_recommendations(st.session_state.forecast_df)
    decision_action = recommendations['primary_action']
    confidence = recommendations['confidence']
    reasoning = recommendations['reasoning']
    evidence = recommendations['evidence']
    
    # Determine styling based on decision
    decision_colors = {
        'BUY': 'decision-buy',
        'SELL': 'decision-sell',
        'HOLD': 'decision-hold',
        'ACCUMULATE': 'decision-accumulate',
        'REDUCE': 'decision-sell'
    }
    
    decision_emojis = {
        'BUY': '🟢',
        'SELL': '🔴',
        'HOLD': '🟡',
        'ACCUMULATE': '🔵',
        'REDUCE': '🟠'
    }
    
    # Display decision box
    decision_class = decision_colors.get(decision_action, 'decision-hold')
    decision_emoji = decision_emojis.get(decision_action, '❓')
    
    st.markdown(f"""
    <div class="decision-box {decision_class}">
        <h3>{decision_emoji} {decision_action} Signal</h3>
        <p><strong>Confidence: {confidence:.1%}</strong></p>
        <p>{reasoning}</p>
    </div>
    """, unsafe_allow_html=True)
    
    # Evidence details
    with st.expander("📋 View Detailed Analysis Evidence"):
        col1, col2, col3 = st.columns(3)
        with col1:
            st.metric("Momentum Score", f"{evidence.get('momentum_score', 0):.2f}")
            st.metric("Current Price", f"${recommendations.get('current_price', 0):.2f}")
        with col2:
            st.metric("Volatility Score", f"{evidence.get('volatility_score', 0):.2f}")
            st.metric("Trend Type", evidence.get('trend', 'N/A'))
        with col3:
            st.metric("Trend Score", f"{evidence.get('trend_score', 0):.2f}")
            st.metric("RSI", f"{evidence.get('rsi', 0):.2f}")
        
        st.markdown("**Analysis Details:**")
        st.json(evidence)
    
    # Current analysis
    st.markdown("---")
    st.subheader("📊 Technical Analysis Dashboard")
    
    analysis = agent.get_analysis()
    
    col1, col2, col3, col4 = st.columns(4)
    
    with col1:
        st.metric("Current Price", f"${analysis['current_price']:.2f}")
    
    with col2:
        ma_20 = analysis['ma_20']
        if ma_20:
            diff = analysis['current_price'] - ma_20
            st.metric("vs MA(20)", f"${diff:.2f}", delta=f"{(diff/ma_20)*100:.2f}%")
    
    with col3:
        if analysis.get('oversold'):
            st.warning("⚠️ Oversold (RSI < 30)")
        elif analysis.get('overbought'):
            st.warning("⚠️ Overbought (RSI > 70)")
        else:
            st.info("✅ Neutral RSI Zone")
        st.metric("RSI", f"{analysis['rsi']:.2f}" if analysis['rsi'] else "N/A")
    
    with col4:
        trend_color = "🟢" if analysis['trend'] == 'Bullish' else "🔴"
        st.metric("Trend", f"{trend_color} {analysis['trend']}")
    
    # Historical price chart
    st.markdown("---")
    st.subheader("📈 Historical Price & Technical Indicators")
    
    tab1, tab2, tab3 = st.tabs(["Price Chart", "RSI & MACD", "Bollinger Bands"])
    
    with tab1:
        fig = go.Figure()
        fig.add_trace(go.Scatter(
            x=agent.data.index,
            y=agent.data['Close'],
            mode='lines',
            name='Close Price',
            line=dict(color='#1f77b4', width=2)
        ))
        
        fig.add_trace(go.Scatter(
            x=agent.technical_features.index,
            y=agent.technical_features['MA_20'],
            mode='lines',
            name='MA(20)',
            line=dict(color='orange', width=2, dash='dash')
        ))
        
        fig.add_trace(go.Scatter(
            x=agent.technical_features.index,
            y=agent.technical_features['MA_50'],
            mode='lines',
            name='MA(50)',
            line=dict(color='red', width=2, dash='dash')
        ))
        
        fig.update_layout(
            title=f"{ticker} - Price & Moving Averages",
            xaxis_title="Date",
            yaxis_title="Price ($)",
            height=500,
            hovermode='x unified',
            template='plotly_white'
        )
        st.plotly_chart(fig, use_container_width=True)
    
    with tab2:
        fig = make_subplots(rows=2, cols=1, shared_xaxes=True, vertical_spacing=0.1)
        
        fig.add_trace(go.Scatter(
            x=agent.technical_features.index,
            y=agent.technical_features['RSI'],
            mode='lines',
            name='RSI',
            line=dict(color='purple', width=2)
        ), row=1, col=1)
        
        fig.add_hline(y=70, line_dash="dash", line_color="red", row=1, col=1, annotation_text="Overbought")
        fig.add_hline(y=30, line_dash="dash", line_color="green", row=1, col=1, annotation_text="Oversold")
        
        fig.add_trace(go.Scatter(
            x=agent.technical_features.index,
            y=agent.technical_features['MACD'],
            mode='lines',
            name='MACD',
            line=dict(color='blue', width=2)
        ), row=2, col=1)
        
        fig.add_trace(go.Scatter(
            x=agent.technical_features.index,
            y=agent.technical_features['Signal_Line'],
            mode='lines',
            name='Signal Line',
            line=dict(color='red', width=2)
        ), row=2, col=1)
        
        fig.update_yaxes(title_text="RSI", row=1, col=1)
        fig.update_yaxes(title_text="MACD", row=2, col=1)
        fig.update_xaxes(title_text="Date", row=2, col=1)
        fig.update_layout(height=600, template='plotly_white', hovermode='x unified')
        st.plotly_chart(fig, use_container_width=True)
    
    with tab3:
        fig = go.Figure()
        fig.add_trace(go.Scatter(
            x=agent.technical_features.index,
            y=agent.technical_features['Close'],
            mode='lines',
            name='Close Price',
            line=dict(color='black', width=2)
        ))
        
        fig.add_trace(go.Scatter(
            x=agent.technical_features.index,
            y=agent.technical_features['BB_Upper'],
            fill=None,
            mode='lines',
            name='Upper Band',
            line=dict(color='rgba(0,0,0,0)')
        ))
        
        fig.add_trace(go.Scatter(
            x=agent.technical_features.index,
            y=agent.technical_features['BB_Lower'],
            fill='tonexty',
            mode='lines',
            name='BB Range',
            line=dict(color='rgba(0,0,0,0)'),
            fillcolor='rgba(0,100,200,0.2)'
        ))
        
        fig.add_trace(go.Scatter(
            x=agent.technical_features.index,
            y=agent.technical_features['BB_Middle'],
            mode='lines',
            name='Middle Band',
            line=dict(color='orange', width=1, dash='dash')
        ))
        
        fig.update_layout(
            title=f"{ticker} - Bollinger Bands",
            xaxis_title="Date",
            yaxis_title="Price ($)",
            height=500,
            hovermode='x unified',
            template='plotly_white'
        )
        st.plotly_chart(fig, use_container_width=True)
    
    # Generate forecasts
    st.markdown("---")
    st.subheader(f"🔮 {forecast_days}-Day Price Forecast")
    
    if st.button("Generate Forecast & AI Prediction", use_container_width=True, type="primary"):
        with st.spinner(f"Forecasting next {forecast_days} days..."):
            forecast_df = agent.forecast(days=forecast_days)
            st.session_state.forecast_df = forecast_df
            
            # Combine historical and forecast
            historical_df = agent.data[['Close']].tail(30).reset_index()
            historical_df.columns = ['Date', 'Forecast']
            
            combined_df = pd.concat([historical_df, forecast_df], ignore_index=True)
            
            # Create forecast chart
            fig = go.Figure()
            
            fig.add_trace(go.Scatter(
                x=historical_df['Date'],
                y=historical_df['Forecast'],
                mode='lines',
                name='Historical',
                line=dict(color='blue', width=2)
            ))
            
            fig.add_trace(go.Scatter(
                x=forecast_df['Date'],
                y=forecast_df['Forecast'],
                mode='lines+markers',
                name='Forecast',
                line=dict(color='green', width=2, dash='dash'),
                marker=dict(size=6)
            ))
            
            fig.update_layout(
                title=f"{ticker} Price Forecast ({forecast_days} days)",
                xaxis_title="Date",
                yaxis_title="Price ($)",
                height=500,
                hovermode='x unified',
                template='plotly_white',
                xaxis_rangeslider_visible=False
            )
            
            st.plotly_chart(fig, use_container_width=True)
            
            # Show forecast table
            st.dataframe(
                forecast_df.assign(Forecast=forecast_df['Forecast'].apply(lambda x: f"${x:.2f}")),
                use_container_width=True,
                hide_index=True
            )
            
            # Forecast statistics
            col1, col2, col3, col4 = st.columns(4)
            
            with col1:
                st.metric("Current Price", f"${analysis['current_price']:.2f}")
            
            with col2:
                avg_forecast = forecast_df['Forecast'].mean()
                st.metric("Avg Forecast", f"${avg_forecast:.2f}", 
                         delta=f"{((avg_forecast - analysis['current_price'])/analysis['current_price']*100):.2f}%")
            
            with col3:
                max_forecast = forecast_df['Forecast'].max()
                st.metric("Highest Forecast", f"${max_forecast:.2f}")
            
            with col4:
                min_forecast = forecast_df['Forecast'].min()
                st.metric("Lowest Forecast", f"${min_forecast:.2f}")
            
            # AI Forecast-based recommendations
            st.markdown("---")
            st.subheader("🤖 AI Agent Forecast-Based Recommendation")
            
            forecast_recommendations = agent.get_recommendations(forecast_df)
            forecast_action = forecast_recommendations['primary_action']
            forecast_confidence = forecast_recommendations['confidence']
            forecast_reasoning = forecast_recommendations['reasoning']
            upside = forecast_recommendations.get('upside_downside_7d', 0)
            price_target = forecast_recommendations.get('price_target_7d', 0)
            
            decision_class = decision_colors.get(forecast_action, 'decision-hold')
            decision_emoji = decision_emojis.get(forecast_action, '❓')
            
            st.markdown(f"""
            <div class="decision-box {decision_class}">
                <h3>{decision_emoji} {forecast_action} - Based on Forecast</h3>
                <p><strong>Confidence: {forecast_confidence:.1%}</strong></p>
                <p>{forecast_reasoning}</p>
                <p><strong>7-Day Price Target: ${price_target:.2f} ({upside:+.2f}%)</strong></p>
            </div>
            """, unsafe_allow_html=True)

else:
    st.info("👈 Enter a ticker symbol and click 'Load Data & Train Model' to begin forecasting.")

# Footer
st.markdown("---")
st.markdown("""
<div style="text-align: center; color: #888;">
    <small>Disclaimer: This AI agent is for educational purposes only. Not financial advice. Always do your own research before investing.</small>
</div>
""", unsafe_allow_html=True)
