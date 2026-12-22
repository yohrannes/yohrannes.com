import os
import sys
import urllib.error
import urllib.request


def check_health():
    port = os.environ.get("PORT", "5000")
    url = f"http://127.0.0.1:{port}/pod-info"
    try:
        with urllib.request.urlopen(url, timeout=4) as response:
            if response.status != 200:
                print(f"Healthcheck failed: unexpected HTTP status {response.status}")
                sys.exit(1)
    except (urllib.error.URLError, OSError) as exc:
        print(f"Healthcheck failed: {exc}")
        sys.exit(1)


if __name__ == "__main__":
    check_health()
    sys.exit(0)
