# Crypto-Price-Tracker
This project is an advanced real-time cryptocurrency tracker built with Streamlit, integrating Binance WebSocket API, Plotly, and AI-based analysis to provide live updates, smart trading signals, portfolio tracking, and market insights.

<img width="1920" height="1080" alt="image" src="https://github.com/user-attachments/assets/3c0d99eb-aa9a-4328-bdda-61b75faee0cd" />
<img width="1803" height="910" alt="image" src="https://github.com/user-attachments/assets/bd1b6717-b01f-41a5-b617-602faf526567" />
<img width="484" height="897" alt="image" src="https://github.com/user-attachments/assets/d51706fc-3068-4342-92cf-5c4e1b89d641" />

🧩 Project Overview

Crypto Tracker Pro connects directly to Binance’s live WebSocket API to receive tick-by-tick market data for multiple cryptocurrencies (BTC, ETH, BNB, SOL, XRP, ADA).
It visualizes real-time price updates, trends, and trading signals — all in an interactive dashboard interface.

The system also integrates additional layers of analytics such as:

AI-generated buy/sell signals,

real-time alert notifications,

live sentiment display,

and user-defined portfolio valuation.

⚙️ Key Technologies Used| Technology                      | Purpose                                                             |
| ------------------------------- | ------------------------------------------------------------------- |
| **Python (asyncio, threading)** | Handles concurrent WebSocket connections for multiple crypto pairs. |
| **Streamlit**                   | Builds an interactive, real-time dashboard for visualization.       |
| **Binance WebSocket API**       | Streams live market prices and trade statistics.                    |
| **Plotly**                      | Renders dynamic charts for price movements and trends.              |
| **Pandas**                      | Manages and logs real-time data to CSV.                             |
| **winsound**                    | Generates audio alerts on specific conditions (Windows only).       |
| **Feedparser**                  | Fetches real-time cryptocurrency news from CoinDesk RSS feed.       |


🚀 Main Features
🔴 Real-Time WebSocket Streaming
Directly connects to Binance WebSocket (wss://stream.binance.com:9443/ws/{symbol}@ticker)
Updates live prices, 24h changes, highs, lows, and volumes per second.

.
📊 Dynamic Dashboard
Displays real-time price, percentage change, volume, and AI-based signal for each selected crypto.
Plots a live updating chart of the selected coins using Plotly.
Automatically updates without manual refresh using Streamlit’s st.rerun() mechanism.

🧠 AI-Based Buy/Sell Signal
Implements a simple trend-based AI:
if prices[-1] > prices[-3] > prices[-5]:
    return "🟢 Buy"
elif prices[-1] < prices[-3] < prices[-5]:
    return "🔴 Sell"
else:
    return "⚪ Neutral"

💼 Portfolio Tracker
Users can input their holdings for each cryptocurrency in the sidebar.
The app calculates the total portfolio value in real-time, converting USD → INR if selected.

.

🔔 Alerts & Notifications

Allows users to set a custom BTC alert threshold.
When the live BTC price crosses that level, the app:
Shows an on-screen warning,
Plays a beep alert (if enabled).

.

💾 Data Logging
Option to save all real-time market data (price, volume, signal) into a CSV file.
Enables historical analysis or machine learning model training later.

⏳ Historical Trend Visualization

Fetches 7-day BTC data using Binance’s REST API.

Displays hourly closing prices to help users analyze medium-term market movement.

📰 Crypto News Integration

Fetches top 5 recent cryptocurrency headlines from CoinDesk RSS Feed.

Provides clickable links directly in the dashboard.

⚙️ Refresh Control

Adjustable update interval (1–10 seconds).

Option to pause auto-refresh to freeze dashboard updates.

🧠 What This Demonstrates (Technical Skills)

This project showcases advanced real-time data engineering and visualization skills:

Asynchronous programming (asyncio, websockets)

Multi-threaded live stream handling

Integration of APIs (WebSocket + REST + RSS)

Data processing and caching using deque

Real-time chart rendering and dynamic UI updates

User interactivity and alert systems

Optional data persistence and CSV logging

🌐 Possible Future Enhancements
Feature	Description
🏆 Global Leaderboard	Show Top 10 gainers/losers from Binance 24h stats.
📱 Mobile View	Add Streamlit responsive design for mobile devices.
📈 Technical Indicators	Add RSI, MACD, EMA overlays using TA-Lib.
🤖 Telegram/Email Alerts	Send live notifications for major price events.
🧮 Machine Learning Forecast	Predict short-term crypto price movements.

