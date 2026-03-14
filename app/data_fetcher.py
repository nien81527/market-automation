import yfinance as yf
from config import WATCH_THRESHOLD_PCT
from retry_utils import retry


def fetch_symbol_data(symbol):
    ticker = yf.Ticker(symbol)
    hist = ticker.history(period="6d")

    if hist.empty or len(hist) < 2:
        raise ValueError(f"{symbol} 沒抓到足夠資料")

    latest = hist.iloc[-1]
    prev = hist.iloc[-2]

    close_price = round(float(latest["Close"]), 2)
    prev_close = round(float(prev["Close"]), 2)
    price_change = round(close_price - prev_close, 2)

    if prev_close != 0:
        change_pct = round((price_change / prev_close) * 100, 2)
    else:
        change_pct = 0.0

    status = "WATCH" if change_pct >= WATCH_THRESHOLD_PCT else "NORMAL"

    return {
        "date": str(hist.index[-1].date()),
        "symbol": symbol,
        "open": round(float(latest["Open"]), 2),
        "high": round(float(latest["High"]), 2),
        "low": round(float(latest["Low"]), 2),
        "prev_close": prev_close,
        "close": close_price,
        "change": price_change,
        "change_pct": change_pct,
        "volume": int(latest["Volume"]),
        "status": status,
    }


def get_latest_data(symbols, logger=None):
    results = []

    for symbol in symbols:
        try:
            item = retry(
                lambda: fetch_symbol_data(symbol),
                retries=3,
                delay=2,
                logger=logger,
            )
            results.append(item)
        except Exception as e:
            if logger:
                logger.error(f"{symbol} 抓取失敗：{e}")
            print(f"{symbol} 抓取失敗：{e}")

    return results