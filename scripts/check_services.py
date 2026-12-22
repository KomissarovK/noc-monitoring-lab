"""Check HTTP availability of local lab services, with JSON output."""
import argparse
import json
import time
from urllib.error import HTTPError, URLError
from urllib.request import urlopen

SERVICES = {
    "zabbix": "http://127.0.0.1:8080/",
    "glpi": "http://127.0.0.1:8081/",
    "demo-web": "http://127.0.0.1:8082/",
}


def check(name, url, timeout=5):
    start = time.monotonic()
    status = None
    error = None
    try:
        with urlopen(url, timeout=timeout) as response:
            status = response.status
    except HTTPError as exc:
        status = exc.code
        error = f"HTTP {exc.code}"
        exc.close()
    except (URLError, TimeoutError, OSError) as exc:
        error = str(exc)
    return {
        "service": name, "url": url, "status": status,
        "ok": status is not None and 200 <= status < 400,
        "latency_ms": round((time.monotonic() - start) * 1000),
        "error": error,
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--timeout", type=float, default=5)
    args = parser.parse_args()
    if args.timeout <= 0:
        parser.error("--timeout must be positive")
    results = [check(name, url, args.timeout) for name, url in SERVICES.items()]
    print(json.dumps(results, ensure_ascii=False, indent=2))
    return 0 if all(row["ok"] for row in results) else 1


if __name__ == "__main__":
    raise SystemExit(main())
