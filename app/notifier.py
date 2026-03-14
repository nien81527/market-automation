import requests
from retry_utils import retry


def _post_discord(webhook_url, payload):
    response = requests.post(webhook_url, json=payload, timeout=10)

    if response.status_code not in (200, 204):
        raise RuntimeError(
            f"Discord 通知失敗：{response.status_code} {response.text}"
        )

    return response


def send_discord_message(webhook_url, message, logger=None):
    if not webhook_url:
        print("Discord webhook_url 未設定，略過通知")
        return

    payload = {"content": message}

    retry(
        lambda: _post_discord(webhook_url, payload),
        retries=3,
        delay=2,
        logger=logger,
    )

    print("Discord 通知發送成功")


def send_error_message(webhook_url, error_message, logger=None):
    if not webhook_url:
        print("Discord webhook_url 未設定，略過錯誤通知")
        return

    payload = {
        "content": f"Market Automation 執行失敗\n```{error_message}```"
    }

    retry(
        lambda: _post_discord(webhook_url, payload),
        retries=3,
        delay=2,
        logger=logger,
    )

    print("Discord 錯誤通知發送成功")