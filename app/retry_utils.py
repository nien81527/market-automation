import time


def retry(func, retries=3, delay=2, exceptions=(Exception,), logger=None):
    last_error = None

    for attempt in range(1, retries + 1):
        try:
            return func()
        except exceptions as e:
            last_error = e

            if logger:
                logger.warning(
                    f"第 {attempt} 次執行失敗：{e}"
                )

            if attempt < retries:
                time.sleep(delay)

    raise last_error