# Stock Price Forecasting AI Agent

A sophisticated AI agent for forecasting stock prices using machine learning and technical analysis, deployed with Streamlit.

## Features

✨ **Advanced AI Forecasting**
- Machine learning models using Random Forest regression
- Technical indicator analysis (MA, RSI, MACD, Bollinger Bands)
- Multi-day price forecasting with confidence metrics
- Real-time data from Yahoo Finance

📊 **Comprehensive Analytics**
- Historical price visualization
- Technical indicator charts (RSI, MACD)
- Bollinger Bands analysis
- Trend identification and signals
- Oversold/Overbought detection

🎯 **Interactive Dashboard**
- Real-time analysis updates
- Customizable forecast periods
- Multiple technical indicators
- Professional visualizations with Plotly

## Installation

1. **Clone or create the project directory:**
```bash
cd "ai agent"
```

2. **Create a virtual environment (recommended):**
```bash
python -m venv venv
source venv/Scripts/activate  # On Windows
# or
source venv/bin/activate  # On macOS/Linux
```

3. **Install dependencies:**
```bash
pip install -r requirements.txt
```

## Quick Start

### Run Locally

```bash
streamlit run app.py
```

The application will open in your default browser at `http://localhost:8501`

### Usage Steps

1. Enter a stock ticker (e.g., AAPL, GOOGL, MSFT)
2. Adjust historical data range (30-730 days)
3. Click "Load Data & Train Model"
4. View current analysis and technical indicators
5. Generate forecasts for your desired timeframe

## Project Structure

```
ai agent/
├── app.py                          # Main Streamlit application
├── stock_forecast_agent.py         # AI forecasting agent
├── requirements.txt                # Project dependencies
├── README.md                       # Documentation
├── .env                            # Environment configuration
├── .streamlit/
│   └── config.toml                 # Streamlit configuration
└── deployment/
    ├── streamlit_deployment.md     # Deployment guide
    └── requirements_prod.txt       # Production dependencies
```

## API Reference

### StockForecastAgent Class

```python
from stock_forecast_agent import StockForecastAgent

# Initialize agent
agent = StockForecastAgent(ticker="AAPL")

# Fetch historical data
agent.fetch_data(days=365)

# Calculate technical indicators
agent.calculate_technical_indicators()

# Train the model
metrics = agent.train_model()

# Generate forecast
forecast = agent.forecast(days=30)

# Get current analysis
analysis = agent.get_analysis()
```

## Model Architecture

### Features Used:
- **Price sequences** (30-day lookback window)
- **Moving averages** (5, 20, 50-day)
- **RSI** (Relative Strength Index)
- **MACD** (Moving Average Convergence Divergence)
- **Bollinger Bands**
- **Momentum** indicators
- **Volume** analysis

### Algorithm:
- **RandomForestRegressor** for price prediction
- **MinMaxScaler** for normalization
- **80/20 train-test split**

## Deployment Options

### Option 1: Streamlit Cloud (Recommended)

1. Push your code to GitHub
2. Connect your GitHub account at [Streamlit Cloud](https://streamlit.io/cloud)
3. Deploy directly from the GitHub repository
4. Free hosting with automatic updates

### Option 2: Heroku

```bash
# Create Heroku app
heroku create your-app-name

# Deploy
git push heroku main

# View logs
heroku logs --tail
```

### Option 3: Docker

```dockerfile
FROM python:3.9-slim

WORKDIR /app
COPY requirements.txt .
RUN pip install -r requirements.txt

COPY . .

CMD ["streamlit", "run", "app.py"]
```

Run with Docker:
```bash
docker build -t stock-forecast .
docker run -p 8501:8501 stock-forecast
```

### Option 4: AWS EC2

1. Launch an EC2 instance
2. Install Python and dependencies
3. Clone your repository
4. Run Streamlit with Nginx reverse proxy
5. Use SSL certificate for HTTPS

See [deployment guide](./deployment/streamlit_deployment.md) for details.

## Configuration

Edit `.streamlit/config.toml` to customize:
- Theme colors
- Server port
- Upload limits
- Logger levels

Edit `.env` for:
- Default ticker
- Historical data range
- Forecast period

## Dependencies

| Package | Purpose |
|---------|---------|
| streamlit | Web framework |
| yfinance | Stock data fetching |
| pandas | Data manipulation |
| numpy | Numerical computing |
| scikit-learn | Machine learning |
| plotly | Interactive visualizations |
| pandas-ta | Technical analysis |

## Performance Tips

1. **Increase forecast accuracy:**
   - Use more historical data (adjust days_history)
   - Experiment with different lookback windows
   - Add more technical indicators

2. **Improve speed:**
   - Cache model predictions using `@st.cache_data`
   - Use lighter models for real-time predictions
   - Cache historical data fetches

3. **Better predictions:**
   - Use ensemble methods
   - Add more complementary indicators
   - Include external data (news sentiment, market indicators)

## Troubleshooting

### "No data found for ticker"
- Verify ticker symbol is correct
- Ensure internet connection is active
- Try a different ticker

### "Module not found" errors
- Ensure virtual environment is activated
- Reinstall requirements: `pip install -r requirements.txt`

### Slow predictions
- Reduce historical data range
- Lower forecast days
- Decrease model complexity

## Disclaimer

⚠️ **Important:** This AI agent is for educational and research purposes only. It is NOT financial advice. Stock market predictions are inherently uncertain. Always:

- Do your own research
- Consult with financial advisors
- Never invest based solely on AI predictions
- Consider your risk tolerance
- Diversify your portfolio

Past performance does not guarantee future results.

## Contributing

Contributions are welcome! Please:

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Submit a pull request

## License

MIT License - See LICENSE file for details

## Support

For issues or questions:
- Open a GitHub issue
- Check existing documentation
- Review requirements compatibility

## Roadmap

- [ ] LSTM deep learning models
- [ ] Real-time portfolio tracking
- [ ] Multi-asset forecasting
- [ ] Backtesting framework
- [ ] Mobile app version
- [ ] API endpoints
- [ ] Email alerts system
- [ ] Sentiment analysis integration

## Authors

Created with ❤️ for stock market enthusiasts and data scientists.

---

**Last Updated:** March 2026
**Version:** 1.0.0
