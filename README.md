# Binance Futures Testnet Trading Bot

Simple CLI trading bot built in Python for placing MARKET and LIMIT orders on Binance Futures Testnet.

## Features
- Market & Limit orders
- BUY / SELL support
- CLI arguments (argparse)
- Logging to file
- Input validation
- Error handling
- Modular structure

## Setup

1. Clone repo
2. Install dependencies

pip install -r requirements.txt

3. Create .env file

API_KEY=your_key
API_SECRET=your_secret

## Run

Market order:
python cli.py --symbol BTCUSDT --side BUY --type MARKET --qty 0.001

Limit order:
python cli.py --symbol BTCUSDT --side SELL --type LIMIT --qty 0.001 --price 80000

## Logs
All API requests and responses are saved to bot.log
