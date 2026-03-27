"""Stock Price Forecasting AI Agent with Advanced Decision-Making"""

import numpy as np
import pandas as pd
from sklearn.preprocessing import MinMaxScaler
from sklearn.linear_model import LinearRegression
from sklearn.ensemble import RandomForestRegressor
import yfinance as yf
from datetime import datetime, timedelta
import warnings
from enum import Enum
from typing import Dict, List, Tuple, Optional

warnings.filterwarnings('ignore')


class SignalAction(Enum):
    """Agent action signals"""
    BUY = "BUY"
    SELL = "SELL"
    HOLD = "HOLD"
    ACCUMULATE = "ACCUMULATE"
    REDUCE = "REDUCE"


class AgentDecision:
    """Represents an agent decision with reasoning"""
    def __init__(self, action: SignalAction, confidence: float, reason: str, evidence: Dict):
        self.action = action
        self.confidence = confidence
        self.reason = reason
        self.evidence = evidence
        self.timestamp = datetime.now()
    
    def __repr__(self):
        return f"Decision(action={self.action.value}, confidence={self.confidence:.2%}, reason='{self.reason}')"


class StockForecastAgent:
    """Advanced AI Agent for forecasting stock prices with decision-making"""
    
    def __init__(self, ticker: str = "AAPL"):
        """
        Initialize the stock forecast agent
        
        Args:
            ticker: Stock ticker symbol (e.g., 'AAPL', 'GOOGL', 'MSFT')
        """
        self.ticker = ticker.upper()
        self.data = None
        self.scaler = MinMaxScaler(feature_range=(0, 1))
        self.model = RandomForestRegressor(n_estimators=100, random_state=42)
        self.technical_features = {}
        self.decisions_history = []
        self.agent_reasoning = []
        
    def fetch_data(self, days: int = 365) -> pd.DataFrame:
        """
        Fetch historical stock data
        
        Args:
            days: Number of days of historical data to fetch
            
        Returns:
            DataFrame with OHLCV data
        """
        end_date = datetime.now()
        start_date = end_date - timedelta(days=days)
        
        print(f"Fetching {self.ticker} data from {start_date.date()} to {end_date.date()}...")
        
        try:
            self.data = yf.download(self.ticker, start=start_date, end=end_date, progress=False)
            if self.data.empty:
                raise ValueError(f"No data found for ticker {self.ticker}")
            return self.data
        except Exception as e:
            raise Exception(f"Error fetching data for {self.ticker}: {str(e)}")
    
    def calculate_technical_indicators(self) -> pd.DataFrame:
        """
        Calculate technical indicators for feature engineering
        
        Returns:
            DataFrame with technical indicators
        """
        df = self.data.copy()
        
        # Moving averages
        df['MA_5'] = df['Close'].rolling(window=5).mean()
        df['MA_20'] = df['Close'].rolling(window=20).mean()
        df['MA_50'] = df['Close'].rolling(window=50).mean()
        
        # RSI (Relative Strength Index)
        delta = df['Close'].diff()
        gain = (delta.where(delta > 0, 0)).rolling(window=14).mean()
        loss = (-delta.where(delta < 0, 0)).rolling(window=14).mean()
        rs = gain / loss
        df['RSI'] = 100 - (100 / (1 + rs))
        
        # MACD
        exp1 = df['Close'].ewm(span=12, adjust=False).mean()
        exp2 = df['Close'].ewm(span=26, adjust=False).mean()
        df['MACD'] = exp1 - exp2
        df['Signal_Line'] = df['MACD'].ewm(span=9, adjust=False).mean()
        
        # Bollinger Bands
        df['BB_Middle'] = df['Close'].rolling(window=20).mean()
        bb_std = df['Close'].rolling(window=20).std()
        df['BB_Upper'] = df['BB_Middle'] + (bb_std * 2)
        df['BB_Lower'] = df['BB_Middle'] - (bb_std * 2)
        
        # Volume features
        df['Volume_MA'] = df['Volume'].rolling(window=20).mean()
        df['Price_Range'] = df['High'] - df['Low']
        
        # Price momentum
        df['Momentum'] = df['Close'] - df['Close'].shift(10)
        
        self.technical_features = df.fillna(method='bfill').fillna(method='ffill')
        return self.technical_features
    
    def prepare_features(self, lookback: int = 30) -> tuple:
        """
        Prepare features for model training
        
        Args:
            lookback: Number of previous days to use for prediction
            
        Returns:
            Tuple of (X_train, y_train, X_test, y_test)
        """
        df = self.technical_features.copy()
        
        # Normalize close prices
        closes = df['Close'].values.reshape(-1, 1)
        scaled_closes = self.scaler.fit_transform(closes)
        
        # Create sequences
        X, y = [], []
        for i in range(len(scaled_closes) - lookback):
            X.append(scaled_closes[i:i+lookback].flatten())
            y.append(scaled_closes[i+lookback, 0])
        
        X = np.array(X)
        y = np.array(y)
        
        # Add technical indicators as features
        tech_features = df[['RSI', 'MACD', 'Momentum']].values
        tech_features = (tech_features - tech_features.mean()) / (tech_features.std() + 1e-8)
        
        X_combined = []
        for i in range(len(X)):
            combined = np.concatenate([X[i], tech_features[i:i+1].flatten()])
            X_combined.append(combined)
        
        X_combined = np.array(X_combined)
        
        # Split into train/test
        train_size = int(len(X_combined) * 0.8)
        X_train, X_test = X_combined[:train_size], X_combined[train_size:]
        y_train, y_test = y[:train_size], y[train_size:]
        
        return X_train, y_train, X_test, y_test
    
    def train_model(self) -> dict:
        """
        Train the forecasting model
        
        Returns:
            Dictionary with training metrics
        """
        X_train, y_train, X_test, y_test = self.prepare_features()
        
        print(f"Training model with {len(X_train)} samples...")
        self.model.fit(X_train, y_train)
        
        # Evaluate
        train_score = self.model.score(X_train, y_train)
        test_score = self.model.score(X_test, y_test)
        
        metrics = {
            'train_r2': train_score,
            'test_r2': test_score,
            'samples_trained': len(X_train),
            'model_type': 'RandomForestRegressor'
        }
        
        return metrics
    
    def forecast(self, days: int = 30) -> pd.DataFrame:
        """
        Forecast stock prices for the next N days
        
        Args:
            days: Number of days to forecast
            
        Returns:
            DataFrame with forecasted prices
        """
        # Get the last sequence for prediction
        df = self.technical_features.copy()
        closes = df['Close'].values.reshape(-1, 1)
        scaled_closes = self.scaler.fit_transform(closes)
        
        last_sequence = scaled_closes[-30:].flatten()
        
        forecasts = []
        current_seq = last_sequence.copy()
        
        for _ in range(days):
            tech_indicators = df[['RSI', 'MACD', 'Momentum']].iloc[-1].values
            tech_indicators = (tech_indicators - df[['RSI', 'MACD', 'Momentum']].values.mean(axis=0)) / \
                            (df[['RSI', 'MACD', 'Momentum']].values.std(axis=0) + 1e-8)
            
            X_input = np.concatenate([current_seq, tech_indicators]).reshape(1, -1)
            pred_scaled = self.model.predict(X_input)[0]
            forecasts.append(pred_scaled)
            
            # Update sequence
            current_seq = np.concatenate([current_seq[1:], [pred_scaled]])
        
        # Inverse transform to get actual prices
        forecasts_array = np.array(forecasts).reshape(-1, 1)
        forecasts_actual = self.scaler.inverse_transform(forecasts_array)
        
        # Create forecast dataframe
        last_date = df.index[-1]
        forecast_dates = [last_date + timedelta(days=i+1) for i in range(days)]
        
        forecast_df = pd.DataFrame({
            'Date': forecast_dates,
            'Forecast': forecasts_actual.flatten()
        })
        
        return forecast_df
    
    def get_analysis(self) -> dict:
        """
        Get detailed analysis of the stock
        
        Returns:
            Dictionary with analysis metrics
        """
        if self.data is None or self.technical_features is None:
            return {}
        
        current_price = self.data['Close'].iloc[-1]
        ma_20 = self.technical_features['MA_20'].iloc[-1]
        rsi = self.technical_features['RSI'].iloc[-1]
        macd = self.technical_features['MACD'].iloc[-1]
        signal_line = self.technical_features['Signal_Line'].iloc[-1]
        
        analysis = {
            'current_price': float(current_price),
            'ma_20': float(ma_20) if pd.notna(ma_20) else None,
            'rsi': float(rsi) if pd.notna(rsi) else None,
            'macd': float(macd) if pd.notna(macd) else None,
            'signal_line': float(signal_line) if pd.notna(signal_line) else None,
            'trend': 'Bullish' if current_price > ma_20 else 'Bearish' if pd.notna(ma_20) else 'Unknown',
            'oversold': rsi < 30 if pd.notna(rsi) else None,
            'overbought': rsi > 70 if pd.notna(rsi) else None,
        }
        
        return analysis
    
    def analyze_momentum(self) -> Tuple[float, str]:
        """
        Analyze price momentum
        
        Returns:
            Tuple of (momentum_score, momentum_signal)
        """
        df = self.technical_features
        momentum = df['Momentum'].iloc[-1]
        momentum_ma = df['Momentum'].rolling(window=14).mean().iloc[-1]
        
        if pd.isna(momentum) or pd.isna(momentum_ma):
            return 0.5, "NEUTRAL"
        
        momentum_strength = abs(momentum) / (abs(momentum_ma) + 1e-8)
        
        if momentum > momentum_ma and momentum > 0:
            signal = "STRONG_UP"
            score = min(0.95, 0.5 + momentum_strength * 0.3)
        elif momentum < momentum_ma and momentum < 0:
            signal = "STRONG_DOWN"
            score = max(0.05, 0.5 - momentum_strength * 0.3)
        else:
            signal = "NEUTRAL"
            score = 0.5
        
        self.agent_reasoning.append(f"Momentum Analysis: {signal} (score: {score:.2f})")
        return score, signal
    
    def analyze_volatility(self) -> Tuple[float, str]:
        """
        Analyze price volatility
        
        Returns:
            Tuple of (volatility_score, risk_level)
        """
        df = self.data['Close'].pct_change().dropna()
        current_vol = df.tail(20).std()
        avg_vol = df.std()
        
        vol_ratio = current_vol / (avg_vol + 1e-8)
        
        if vol_ratio > 1.5:
            risk = "HIGH"
            score = 0.2
        elif vol_ratio > 1.0:
            risk = "MODERATE"
            score = 0.5
        else:
            risk = "LOW"
            score = 0.8
        
        self.agent_reasoning.append(f"Volatility Analysis: {risk} Risk (ratio: {vol_ratio:.2f})")
        return score, risk
    
    def analyze_trend_strength(self) -> Tuple[float, str]:
        """
        Analyze the strength of current trend
        
        Returns:
            Tuple of (trend_strength_score, trend_type)
        """
        df = self.technical_features
        current = df['Close'].iloc[-1]
        ma5 = df['MA_5'].iloc[-1]
        ma20 = df['MA_20'].iloc[-1]
        ma50 = df['MA_50'].iloc[-1]
        
        alignment = 0
        if current > ma5 > ma20 > ma50:
            trend = "STRONG_UPTREND"
            alignment = 1.0
        elif current < ma5 < ma20 < ma50:
            trend = "STRONG_DOWNTREND"
            alignment = 0.0
        elif current > ma20:
            trend = "UPTREND"
            alignment = 0.7
        elif current < ma20:
            trend = "DOWNTREND"
            alignment = 0.3
        else:
            trend = "NEUTRAL"
            alignment = 0.5
        
        self.agent_reasoning.append(f"Trend Analysis: {trend} (strength: {alignment:.2f})")
        return alignment, trend
    
    def make_decision(self, forecast_prices: np.ndarray = None) -> AgentDecision:
        """
        Make an intelligent buying/selling decision
        
        Args:
            forecast_prices: Forecasted prices for next N days
            
        Returns:
            AgentDecision with action and reasoning
        """
        analysis = self.get_analysis()
        momentum_score, momentum_signal = self.analyze_momentum()
        volatility_score, volatility_risk = self.analyze_volatility()
        trend_score, trend_type = self.analyze_trend_strength()
        
        # Composite score
        weights = {'momentum': 0.3, 'volatility': 0.2, 'trend': 0.5}
        composite_score = (
            momentum_score * weights['momentum'] +
            volatility_score * weights['volatility'] +
            trend_score * weights['trend']
        )
        
        # Determine action
        if composite_score > 0.7:
            action = SignalAction.BUY if momentum_score > 0.5 else SignalAction.ACCUMULATE
            confidence = min(composite_score, 0.95)
            reason = f"Strong {trend_type} detected with {momentum_signal} momentum"
        elif composite_score > 0.55:
            action = SignalAction.ACCUMULATE
            confidence = composite_score
            reason = f"Moderate {trend_type} with {volatility_risk} volatility"
        elif composite_score > 0.45:
            action = SignalAction.HOLD
            confidence = 0.5
            reason = f"Mixed signals: {trend_type}, {momentum_signal}, {volatility_risk} volatility"
        elif composite_score > 0.3:
            action = SignalAction.REDUCE
            confidence = 1 - composite_score
            reason = f"Weak {trend_type} with {momentum_signal} momentum"
        else:
            action = SignalAction.SELL
            confidence = min(1 - composite_score, 0.95)
            reason = f"Strong {trend_type} detected with {momentum_signal} momentum"
        
        evidence = {
            'momentum_score': float(momentum_score),
            'volatility_score': float(volatility_score),
            'trend_score': float(trend_score),
            'composite_score': float(composite_score),
            'rsi': float(analysis.get('rsi', 0)),
            'trend': trend_type,
            'momentum': momentum_signal,
            'volatility': volatility_risk,
        }
        
        decision = AgentDecision(action, confidence, reason, evidence)
        self.decisions_history.append(decision)
        
        return decision
    
    def get_recommendations(self, forecast_df: pd.DataFrame = None) -> Dict:
        """
        Get trading recommendations based on analysis
        
        Args:
            forecast_df: DataFrame with price forecasts
            
        Returns:
            Dictionary with recommendations and reasoning
        """
        decision = self.make_decision()
        self_analysis = self.get_analysis()
        
        recommendations = {
            'primary_action': decision.action.value,
            'confidence': float(decision.confidence),
            'reasoning': decision.reason,
            'detailed_reasoning': self.agent_reasoning[-10:],  # Last 10 reasoning steps
            'evidence': decision.evidence,
            'current_price': self_analysis.get('current_price'),
            'timestamp': datetime.now().isoformat(),
        }
        
        # If forecasts available, add price targets
        if forecast_df is not None and len(forecast_df) > 0:
            future_avg = forecast_df['Forecast'].head(7).mean()
            current = self_analysis.get('current_price')
            upside = ((future_avg - current) / current * 100) if current else 0
            recommendations['price_target_7d'] = float(future_avg)
            recommendations['upside_downside_7d'] = float(upside)
        
        return recommendations
