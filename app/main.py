from data_fetcher import get_latest_data
from sheets_writer import append_rows
from summary import generate_summary
from notifier import send_discord_message, send_error_message
from config import SYMBOLS, SPREADSHEET_ID, SHEET_NAME, DISCORD_WEBHOOK_URL
from logger import setup_logger
from trading_day import is_trading_day, is_after_market_close, get_market_session


logger = setup_logger()


def build_rows(data):
    rows = []

    for item in data:
        rows.append([
            item["date"],
            item["symbol"],
            item["open"],
            item["high"],
            item["low"],
            item["prev_close"],
            item["close"],
            item["change"],
            f'{item["change_pct"]}%',
            item["volume"],
            item["status"],
        ])

    return rows


def main():
    try:
        logger.info("程式開始執行")

        if not is_trading_day():
            logger.info("今天不是美股交易日，略過執行")
            print("今天不是美股交易日，略過執行")
            return

        if not is_after_market_close():
            session = get_market_session()
            logger.info(f"目前尚未收盤，市場狀態：{session}，略過執行")
            print(f"目前尚未收盤，市場狀態：{session}，略過執行")
            return

        data = get_latest_data(SYMBOLS, logger=logger)

        if not data:
            logger.warning("沒有抓到任何資料")
            print("沒有抓到任何資料")
            return

        rows = build_rows(data)
        append_rows(SPREADSHEET_ID, SHEET_NAME, rows)
        logger.info("成功寫入 Google Sheets")

        summary_text = generate_summary(data)

        print("寫入完成")
        print()
        print(summary_text)

        send_discord_message(DISCORD_WEBHOOK_URL, summary_text, logger=logger)
        logger.info("成功發送 Discord 通知")

    except Exception as e:
        error_message = str(e)
        logger.exception("程式執行失敗")
        print(f"程式執行失敗：{error_message}")
        send_error_message(DISCORD_WEBHOOK_URL, error_message, logger=logger)


if __name__ == "__main__":
    main()