This public version uses simplified demo rules and example symbols. Private investment logic, personal configuration, and credentials are excluded.
# Market Automation

A Python-based market data automation project that fetches daily stock and ETF data, writes results to Google Sheets, generates rule-based summaries, and sends notifications to Discord.

## Project Summary

Built a Python-based automation pipeline that retrieves daily market data, writes structured results into Google Sheets, generates rule-based summaries, and sends notifications through Discord. The project demonstrates API integration, automation workflow design, scheduling, configuration management, and modular Python development.

## Features

- Fetch daily market data for configured symbols
- Calculate price change and percentage change
- Write data into Google Sheets automatically
- Generate daily summary reports
- Send summary notifications to Discord
- Run automatically on a daily schedule with Windows Task Scheduler
- Manage configuration using `.env`

## Tech Stack

- Python
- yfinance
- Google Sheets API
- Discord Webhook
- Windows Task Scheduler

## Project Structure

```text
market-automation/
├─ .venv/
├─ app/
│  ├─ main.py
│  ├─ config.py
│  ├─ data_fetcher.py
│  ├─ sheets_writer.py
│  ├─ summary.py
│  └─ notifier.py
├─ .env
├─ .env.example
├─ .gitignore
├─ credentials.json
├─ token.json
├─ requirements.txt
└─ README.md
```

## Workflow

1. Fetch market data for configured symbols
2. Calculate derived fields such as price change and percentage change
3. Append rows to Google Sheets
4. Generate a daily summary
5. Send the summary to Discord
6. Run automatically every day through Task Scheduler

## Setup

### 1. Clone the project

```bash
git clone <your-repo-url>
cd market-automation
```

### 2. Create a virtual environment

```bash
python -m venv .venv
```

### 3. Activate the virtual environment

On Windows Command Prompt:

```bash
.venv\Scripts\activate.bat
```

Or run Python directly from the virtual environment:

```bash
.\.venv\Scripts\python.exe
```

### 4. Install dependencies

```bash
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
```

## Environment Variables

Create a `.env` file in the project root.

Example:

```env
SPREADSHEET_ID=your_spreadsheet_id
SHEET_NAME=Sheet1
DISCORD_WEBHOOK_URL=your_discord_webhook_url
WATCH_THRESHOLD_PCT=2.0
SYMBOLS=VOO,QQQ,GOOGL,TSLA
```

You can copy from `.env.example`.

## Google Sheets API Setup

1. Create a Google Cloud project
2. Enable Google Sheets API
3. Create OAuth credentials for a Desktop App
4. Download `credentials.json`
5. Put `credentials.json` in the project root
6. Run the script once to complete OAuth authorization
7. `token.json` will be generated automatically after successful authorization

## Run the Project

```bash
.\.venv\Scripts\python.exe app\main.py
```

## Google Sheet Columns

Example columns:

```text
Date | Symbol | Open | High | Low | Prev Close | Close | Change | Change % | Volume | Status
```

## Notification Output

Example summary:

```text
=== Daily Market Summary ===

Top Gainers:
- TSLA: 245.31 (+6.22, +2.60%)

Top Losers:
- GOOGL: 168.20 (-2.15, -1.26%)

Watch List:
- TSLA: 245.31 (+6.22, +2.60%)

All Symbols:
- VOO: Close=615.23, Change=-0.07%, Status=NORMAL
- QQQ: Close=523.88, Change=+0.60%, Status=NORMAL
```

## Scheduling

This project can be automated using Windows Task Scheduler.

Recommended settings:

- Program/script:
  - `C:\Users\YourName\path\to\market-automation\.venv\Scripts\python.exe`
- Add arguments:
  - `app\main.py`
- Start in:
  - `C:\Users\YourName\path\to\market-automation`

## Notes

- Do not commit `.env`, `credentials.json`, or `token.json`
- Use `.env.example` as a public-safe template
- The public version of this project can use simplified rules instead of private investment logic

## Future Improvements

- Move from `yfinance` to a more formal market data API
- Add email or Telegram notifications
- Add better logging and retry handling
- Support multiple rule sets
- Deploy to cloud scheduling environments
- Add unit tests

## Disclaimer

This project is for automation practice, data workflow design, and personal productivity use. It is not financial advice.