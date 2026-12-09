# HTTP Status Checker

![Python](https://img.shields.io/badge/Python-3.8%2B-blue)
![License](https://img.shields.io/badge/License-MIT-green)
![Platform](https://img.shields.io/badge/Platform-Windows%20%7C%20macOS%20%7C%20Linux-lightgrey)

Check the HTTP status code of any URL (or a whole list from a file) and see at a glance whether each site is up, redirected, or down.

## Features

- Check one URL or many in a single run
- Read URLs from a file with `--file`
- Follows redirects and shows the final URL
- Human-readable meaning for every status code (200, 404, 500, ...)
- Configurable timeout with `--timeout`

## How to Run

```bash
python3 http_status_checker.py
```

```
python3 http_status_checker.py https://example.com
python3 http_status_checker.py https://example.com https://httpbin.org/status/404
python3 http_status_checker.py --file urls.txt
```

No installation needed — Python standard library only, no extra packages, no API keys.

## Example Output

```
URL                                           Status   Result
--------------------------------------------------------------------------------
https://example.com                           200      OK [OK]
https://httpbin.org/status/404                404      Not Found [FAIL]
```

## Author

**Shabd Vyas** — Junior AI Engineer

- GitHub: [github.com/shabdvyas](https://github.com/shabdvyas)
- Portfolio: [shabdvyas.in](https://shabdvyas.in)
