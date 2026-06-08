# Binance Futures Trading Bot

A simplified Python trading bot that places Market and Limit orders on Binance Futures Demo environment via CLI.

---

## Setup Steps

### 1. Clone the repository
git clone https://github.com/faizal911/trading_bot
cd trading_bot

### 2. Install dependencies
pip install -r requirements.txt

### 3. Configure API keys
Create a `.env` file in the root folder:
API_KEY=your_api_key_here
API_SECRET=your_secret_key_here

---

## How to Run

### Place a MARKET order
python cli.py --symbol BTCUSDT --side BUY --type MARKET --quantity 0.01

### Place a LIMIT order
python cli.py --symbol BTCUSDT --side SELL --type LIMIT --quantity 0.01 --price 65000

---

## CLI Arguments

| Argument   | Required        | Description                          |
|------------|-----------------|--------------------------------------|
| --symbol   | Yes             | Trading pair e.g. BTCUSDT, ETHUSDT   |
| --side     | Yes             | BUY or SELL                          |
| --type     | Yes             | MARKET or LIMIT                      |
| --quantity | Yes             | Order quantity e.g. 0.01             |
| --price    | Only for LIMIT  | Limit price e.g. 65000               |

---

## Project Structure

trading_bot/
  bot/
    __init__.py
    client.py         # Binance API connection and request signing
    orders.py         # Order placement logic
    validators.py     # Input validation
    logging_config.py # Logging setup
  cli.py              # CLI entry point
  .env                # API credentials (not committed to Git)
  README.md
  requirements.txt

---

## Assumptions

- Uses Binance Demo Trading environment (demo-fapi.binance.com)
- Valid symbols: BTCUSDT, ETHUSDT, BNBUSDT
- LIMIT orders require --price argument
- Logs are saved to logs/trading_bot.log

---

## Log Files

Log files are auto-generated in the logs/ folder after running orders.