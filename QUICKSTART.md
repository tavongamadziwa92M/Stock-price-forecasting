# Quick Start Guide for Stock Price Forecasting AI Agent

## 🚀 Getting Started in 2 Minutes

### Option 1: Automated Setup (Recommended)

**Windows:**
```cmd
setup.bat
```

**macOS/Linux:**
```bash
chmod +x setup.sh
./setup.sh
```

### Option 2: Manual Setup

1. **Create virtual environment:**
   ```bash
   python -m venv venv
   
   # Activate it
   # Windows:
   venv\Scripts\activate
   # macOS/Linux:
   source venv/bin/activate
   ```

2. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

3. **Run the app:**
   ```bash
   streamlit run app.py
   ```

4. **Open browser:**
   - Visit: http://localhost:8501

---

## 📊 Using the App

1. **Enter Stock Ticker:**
   - Example: AAPL, GOOGL, MSFT, TSLA, AMZN

2. **Adjust Settings:**
   - Historical data range (default: 365 days)
   - Forecast period (default: 30 days)

3. **Load & Train:**
   - Click "Load Data & Train Model"
   - Wait for model training to complete

4. **View Analysis:**
   - Current price & trend
   - Technical indicators
   - Historical charts

5. **Generate Forecast:**
   - Click "Generate Forecast"
   - View 30-day price predictions
   - See forecast statistics

---

## 🔧 Customization

### Change Default Ticker
Edit `.env`:
```
DEFAULT_TICKER=MSFT
```

### Adjust Technical Indicators
Edit `stock_forecast_agent.py`:
```python
# Modify indicator parameters
df['MA_20'] = df['Close'].rolling(window=20).mean()  # Change window size
df['RSI'] = 100 - (100 / (1 + rs))  # RSI settings
```

### Customize Colors
Edit `.streamlit/config.toml`:
```toml
[theme]
primaryColor = "#FF5733"
backgroundColor = "#FFFFFF"
secondaryBackgroundColor = "#F0F0F0"
textColor = "#262730"
```

---

## 📈 Example Workflows

### Analyze Apple Stock
```
1. Enter: AAPL
2. Keep historical: 365 days
3. Forecast: 30 days
4. Click "Load Data & Train Model"
5. Review technical analysis
6. Generate forecast
```

### Quick Market Check
```
1. Enter any ticker
2. Reduce historical to 90 days
3. Forecast 7 days
4. Check oversold/overbought signals
```

---

## ⚡ Performance Tips

- **Faster first run:** App caches data after first load
- **Accurate predictions:** Use at least 180 days of data
- **Real-time updates:** Run on always-on machine/server

---

## 🆘 Troubleshooting

**"No module named streamlit"**
```bash
pip install -r requirements.txt
```

**"Ticker not found"**
- Verify ticker symbol (check Yahoo Finance)
- Try: AAPL, GOOGL, MSFT, TSLA, AMZN

**"App not loading"**
- Check internet connection
- Restart: `streamlit run app.py`
- Clear cache: Delete `.streamlit/cache`

**"Memory error"**
- Reduce historical days (try 180 instead of 365)
- Reduce forecast days (try 14 instead of 30)

---

## 📚 Learn More

- [Streamlit Docs](https://docs.streamlit.io/)
- [Technical Analysis](https://en.wikipedia.org/wiki/Technical_analysis)
- [Machine Learning](https://scikit-learn.org/stable/)
- [Yahoo Finance API](https://finance.yahoo.com/)

---

## ⚠️ Important Disclaimer

This tool is for **educational purposes only**. It is NOT financial advice.

**Risks:**
- Market dynamics change constantly
- Past performance ≠ future results
- Always consult financial advisors
- Never invest based solely on predictions

---

**Ready to forecast?** Start with AAPL and explore! 🚀
