"""
wallet/retry.py
"""

import time
from functools import wraps


def retry(max_attempts=3, delay=1, backoff=2, exceptions=(Exception,)):
    def decorator(func):
        @wraps(func)
        def wrapper(*args, **kwargs):
            wait = delay
            last_error = None

            for attempt in range(max_attempts):
                try:
                    return func(*args, **kwargs)

                except exceptions as err:
                    last_error = err

                    if attempt == max_attempts - 1:
                        raise

                    time.sleep(wait)
                    wait *= backoff

            raise last_error

        return wrapper

    return decorator
