def is_prime(n):
    if n < 2:
        return False
    for i in range(2, int(n**0.5) + 1):
        if n % i == 0:
            return False
    return True


def fetch_url(url):
    import requests

    try:
        response = requests.get(url)
        return response.status_code
    except Exception:
        return None


async def fetch_url_async(session, url):
    try:
        async with session.get(url) as response:
            return response.status
    except Exception:
        return None
