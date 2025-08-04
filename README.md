# Nifty Signal Bot (Render Version)

## Features
- Sends intraday trading signals for Nifty/Sensex
- Includes entry, SL, target, CE/PE strike
- Uses indicators like VWAP, RSI, MACD
- Sends messages via Telegram every 15 minutes using a Render cron job

## Setup

1. Fork this repo to your GitHub
2. Go to https://render.com
3. Create a new Background Worker
4. Add environment variables:
   - BOT_TOKEN = your Telegram bot token
   - CHAT_ID = your Telegram ID
