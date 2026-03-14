from datetime import datetime, time
from zoneinfo import ZoneInfo
import pandas_market_calendars as mcal


NYSE = mcal.get_calendar("NYSE")
US_TZ = ZoneInfo("America/New_York")


def get_us_now():
    return datetime.now(US_TZ)


def is_trading_day():
    us_now = get_us_now()
    today_str = us_now.strftime("%Y-%m-%d")
    schedule = NYSE.schedule(start_date=today_str, end_date=today_str)
    return not schedule.empty


def is_after_market_close():
    us_now = get_us_now()

    if not is_trading_day():
        return False

    market_close = us_now.replace(hour=16, minute=0, second=0, microsecond=0)
    return us_now >= market_close


def get_market_session():
    us_now = get_us_now()

    if not is_trading_day():
        return "休市"

    current_time = us_now.time()

    premarket_start = time(4, 0)
    market_open = time(9, 30)
    market_close = time(16, 0)
    after_hours_end = time(20, 0)

    if premarket_start <= current_time < market_open:
        return "盤前"
    elif market_open <= current_time < market_close:
        return "盤中"
    elif market_close <= current_time < after_hours_end:
        return "盤後"
    else:
        return "休市"