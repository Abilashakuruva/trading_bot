# Binance Futures Trading Bot (Testnet)

## Setup
1. Create Binance Futures Testnet account
2. Generate API Key & Secret
3. Create `.env` file using `.env.example`
4. Install dependencies:
   pip install -r requirements.txt

## Run Examples

### MARKET Order
python cli.py --symbol BTCUSDT --side BUY --type MARKET --quantity 0.01

### LIMIT Order
python cli.py --symbol BTCUSDT --side SELL --type LIMIT --quantity 0.01 --price 45000

## Notes
- USDT-M Futures only
- Testnet environment only
- Logs stored in `trading.log`
- API keys are never logged

## venv\Scripts\activate