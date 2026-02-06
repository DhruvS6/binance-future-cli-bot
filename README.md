# Binance Futures CLI Trading Bot

A Python Command Line Interface (CLI) application that allows users to place and manage orders on **Binance Futures Testnet (USDT-M)**.
---

## Features

- Place **Market Orders**
- Place **Limit Orders**
- Place **Stop-Limit Orders**
- Support for **BUY / SELL**
- Command Line Interface using **Typer**
- Logging of API requests and errors
- Get Order Status
- Environment Variable support for API keys
- Structured and reusable code architecture

---

## Tech Stack

- Python 
- python-binance
- Typer
- Logging
- python-dotenv

---

## Project Structure
binance-future-cli-bot/
├── main.py # CLI layer
├── binance_client.py # Binance API layer
├── logger.py # Logging setup
├── requirements.txt
├── .env # API keys (not pushed to Git)
└── README.md

## Installation

### 1. Clone Repository
git clone https://github.com/
<your-username>/binance-future-cli-bot.git
cd binance-future-cli-bot

### 2. Create Virtual Environment
python -m venv venv
venv\Scripts\activate

### 3. Install Dependencies
pip install -r requirements.txt

### 4. Environment Variables

create a `.env` file in the project root
BINANCE_KEY = your_api_key
BINANCE_SECRET = your_app_secret

## Usage

### 1. Market order
python main.py BTCUSDT BUY MARKET 0.03

### 2. Limit Order
python main.py BTCUSDT BUY LIMIT 0.01 --price 45000

### 3. Stop-Limit Order
python main.py BTCUSDT BUY STOP_LIMIT 0.01 --price 69100 --stop-price 69000

## Order Type Supported

| Type | Description |
| ---- | ----------- |
| MARKET | Executes Instantly at current market price |
| LIMIT | Executes when prices reaches a specified value |
| STOP_LIMIT | Triggers a LIMIT after stop price is hit |
 
___

## Error Handling

The application handles:
- Invalid CLI inputs
- API authentication errors
- Network failures
- Binance trading rule violations

# Author
Dhruv Singhania