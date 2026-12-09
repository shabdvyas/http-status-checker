#!/usr/bin/env python3
"""
HTTP Status Checker - check the status code of one or more URLs.

Usage:
    python3 http_status_checker.py https://example.com
    python3 http_status_checker.py https://example.com https://httpbin.org/status/404
    python3 http_status_checker.py --file urls.txt
    python3 http_status_checker.py --timeout 5 https://example.com
"""
import argparse
import sys
import urllib.error
import urllib.request

STATUS_MEANINGS = {
    200: "OK", 201: "Created", 204: "No Content",
    301: "Moved Permanently", 302: "Found", 304: "Not Modified",
    400: "Bad Request", 401: "Unauthorized", 403: "Forbidden",
    404: "Not Found", 405: "Method Not Allowed", 429: "Too Many Requests",
    500: "Internal Server Error", 502: "Bad Gateway", 503: "Service Unavailable",
}


def check_url(url, timeout=10):
    """Return (status_code, final_url, error) for a URL."""
    if not url.startswith(("http://", "https://")):
        url = "https://" + url
    request = urllib.request.Request(url, method="HEAD")
    try:
        with urllib.request.urlopen(request, timeout=timeout) as response:
            return response.status, response.geturl(), None
    except urllib.error.HTTPError as exc:
        return exc.code, exc.geturl(), None
    except urllib.error.URLError as exc:
        # Some servers reject HEAD; retry with GET.
        try:
            with urllib.request.urlopen(url, timeout=timeout) as response:
                return response.status, response.geturl(), None
        except Exception as exc2:  # noqa: BLE001 - report any failure
            return None, url, str(exc2)
    except Exception as exc:  # noqa: BLE001
        return None, url, str(exc)


def describe(code):
    if code is None:
        return "Unreachable"
    return STATUS_MEANINGS.get(code, "Unknown status")


def main():
    parser = argparse.ArgumentParser(description="HTTP Status Checker")
    parser.add_argument("urls", nargs="*", help="URL(s) to check")
    parser.add_argument("--file", help="File with one URL per line")
    parser.add_argument("--timeout", type=int, default=10, help="Timeout in seconds (default: 10)")
    args = parser.parse_args()

    urls = list(args.urls)
    if args.file:
        try:
            with open(args.file, encoding="utf-8") as fh:
                urls += [line.strip() for line in fh if line.strip()]
        except OSError as exc:
            print(f"Error reading file: {exc}")
            return 1
    if not urls:
        urls = ["https://example.com"]

    print(f"{'URL':<45} {'Status':<8} Result")
    print("-" * 80)
    for url in urls:
        code, final, error = check_url(url, args.timeout)
        if error:
            print(f"{url:<45} {'---':<8} Error: {error}")
        else:
            mark = "OK" if code and 200 <= code < 400 else "FAIL"
            extra = f" -> {final}" if final != url else ""
            print(f"{url:<45} {code:<8} {describe(code)} [{mark}]{extra}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
