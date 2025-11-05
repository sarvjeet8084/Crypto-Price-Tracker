import streamlit as st
import asyncio
import json
import threading
import websockets
import time
from collections import deque
import plotly.graph_objects as go
import pandas as pd
import random
import requests
import winsound
from datetime import datetime

# ----------------------------
# Streamlit Page Configuration
# ----------------------------
st.set_page_config(page_title="Crypto Tracker Pro", page_icon="💰", layout="wide")
st.title("💰 **Crypto Tracker Pro — Real-Time & AI Insights**")

# ----------------------------
# Sidebar Controls
# ----------------------------
st.sidebar.header("⚙️ Controls")

symbols = st.sidebar.multiselect(
    "Select Cryptocurrencies",
    ["BTCUSDT", "ETHUSDT", "BNBUSDT", "SOLUSDT", "XRPUSDT", "ADAUSDT"],
    default=["BTCUSDT", "ETHUSDT"]
)

currency = st.sidebar.selectbox("Display Currency", ["USD", "INR"])
conversion_rate = 83.1 if currency == "INR" else 1

alert_price = st.sidebar.number_input("Set BTC Alert Price", min_value=0.0, value=70000.0)
enable_sound = st.sidebar.checkbox("🔔 Enable Sound Alerts", value=False)
log_data = st.sidebar.checkbox("💾 Save Data to CSV", value=False)
auto_refresh = st.sidebar.checkbox("♻️ Auto Refresh", value=True)
refresh_interval = st.sidebar.slider("Refresh Interval (seconds)", 1, 10, 2)

# Portfolio section
st.sidebar.header("💼 Portfolio")
portfolio = {s: st.sidebar.number_input(f"{s} Holdings", min_value=0.0, value=0.0) for s in symbols}

# Shared data containers
crypto_data = {s: {"price": 0.0, "change": 0.0, "high": 0.0, "low": 0.0, "vol": 0.0, "updated": ""} for s in symbols}
price_history = {s: deque(maxlen=200) for s in symbols}
time_history = {s: deque(maxlen=200) for s in symbols}
data_log = []

# ---------------------------
# Async WebSocket Tracker
# ---------------------------
async def track_crypto(symbol):
    url = f"wss://stream.binance.com:9443/ws/{symbol.lower()}@ticker"
    async with websockets.connect(url) as ws:
        print(f"Connected to Binance WebSocket for {symbol}")
        while True:
            try:
                msg = await ws.recv()
                data = json.loads(msg)
                crypto_data[symbol]["price"] = float(data["c"])
                crypto_data[symbol]["change"] = float(data["P"])
                crypto_data[symbol]["high"] = float(data["h"])
                crypto_data[symbol]["low"] = float(data["l"])
                crypto_data[symbol]["vol"] = float(data["v"])
                crypto_data[symbol]["updated"] = time.strftime("%H:%M:%S")
            except Exception as e:
                print(f"Error for {symbol}: {e}")
                await asyncio.sleep(2)

def run_async_loop(loop, symbol):
    asyncio.set_event_loop(loop)
    loop.run_until_complete(track_crypto(symbol))

# Start threads
for sym in symbols:
    loop = asyncio.new_event_loop()
    threading.Thread(target=run_async_loop, args=(loop, sym), daemon=True).start()

# ---------------------------
# Helper Functions
# ---------------------------
def get_historical_data(symbol, interval="1h", limit=24):
    """Fetch past price data for trend chart"""
    url = f"https://api.binance.com/api/v3/klines?symbol={symbol}&interval={interval}&limit={limit}"
    res = requests.get(url).json()
    df = pd.DataFrame(res, columns=[
        "time", "open", "high", "low", "close", "volume", "_1", "_2", "_3", "_4", "_5", "_6"
    ])
    df["time"] = pd.to_datetime(df["time"], unit="ms")
    df["close"] = df["close"].astype(float)
    return df

def get_market_news():
    """Fetch top crypto news (using CoinDesk RSS)"""
    try:
        import feedparser
        feed = feedparser.parse("https://www.coindesk.com/arc/outboundfeeds/rss/")
        news_list = [{"title": e.title, "link": e.link} for e in feed.entries[:5]]
        return news_list
    except Exception:
        return [{"title": "Unable to fetch news", "link": "#"}]

def buy_sell_signal(prices):
    """Simple AI-based trend detection"""
    if len(prices) < 5:
        return "⚪ Neutral"
    if prices[-1] > prices[-3] > prices[-5]:
        return "🟢 Buy"
    elif prices[-1] < prices[-3] < prices[-5]:
        return "🔴 Sell"
    else:
        return "⚪ Neutral"

# ---------------------------
# Streamlit Live Dashboard
# ---------------------------
chart_area = st.container()
alert_placeholder = st.empty()
download_placeholder = st.empty()

while True:
    portfolio_value = 0
    st.subheader("📈 Live Crypto Dashboard")

    for symbol in symbols:
        data = crypto_data[symbol]
        price = data["price"] * conversion_rate
        change = data["change"]
        high = data["high"] * conversion_rate
        low = data["low"] * conversion_rate
        vol = data["vol"]
        updated = data["updated"]

        if price > 0:
            st.markdown(f"### 🪙 {symbol}")
            col1, col2, col3, col4, col5, col6 = st.columns(6)
            col1.metric("Price", f"{currency} {price:,.2f}")
            col2.metric("24h Change", f"{change:+.2f}%")
            col3.metric("High", f"{currency} {high:,.2f}")
            col4.metric("Low", f"{currency} {low:,.2f}")
            col5.metric("Volume", f"{vol:,.2f}")
            signal = buy_sell_signal(list(price_history[symbol]))
            col6.metric("Signal", signal)
            st.caption(f"Last Updated: {updated}")

            price_history[symbol].append(price)
            time_history[symbol].append(updated)

            # Chart
            fig = go.Figure()
            fig.add_trace(go.Scatter(
                x=list(time_history[symbol]),
                y=list(price_history[symbol]),
                mode="lines+markers",
                name=symbol,
                line=dict(width=2)
            ))
            fig.update_layout(template="plotly_dark", height=350)
            chart_area.plotly_chart(fig, use_container_width=True)

            # Alert
            if symbol == "BTCUSDT" and price >= alert_price:
                alert_placeholder.warning(f"🚨 ALERT: {symbol} crossed {currency} {alert_price:,.2f}!")
                if enable_sound:
                    winsound.Beep(1500, 500)

            # Portfolio
            portfolio_value += portfolio[symbol] * price

            # Logging
            if log_data:
                data_log.append({
                    "symbol": symbol,
                    "time": updated,
                    "price": price,
                    "change": change,
                    "volume": vol,
                    "signal": signal
                })

    # Portfolio Summary
    st.success(f"💼 Total Portfolio Value: {currency} {portfolio_value:,.2f}")

    # Historical Trend (BTC)
    st.markdown("#### ⏳ 7-Day BTC Price Trend")
    hist_df = get_historical_data("BTCUSDT", "1h", 168)
    fig2 = go.Figure()
    fig2.add_trace(go.Scatter(x=hist_df["time"], y=hist_df["close"], mode="lines", name="BTC"))
    fig2.update_layout(template="plotly_dark", height=300)
    st.plotly_chart(fig2, use_container_width=True)

    # News Feed
    st.markdown("#### 📰 Latest Crypto News")
    for n in get_market_news():
        st.markdown(f"- [{n['title']}]({n['link']})")

    # Save Data
    if log_data and len(data_log) >= 20:
        df = pd.DataFrame(data_log)
        df.to_csv("crypto_live_log.csv", index=False)
        data_log.clear()

        csv = df.to_csv(index=False).encode("utf-8")
        download_placeholder.download_button("⬇️ Download Live Data CSV", csv, "crypto_data.csv", "text/csv")

    if not auto_refresh:
        st.info("⏸ Auto-refresh disabled.")
        break

    time.sleep(refresh_interval)
    st.rerun()
