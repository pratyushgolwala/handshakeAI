# Access Log Summary Report

An Apache-style access log is located at `/app/access.log`. Analyze the traffic
and produce a small JSON summary report.

## Task

Write your findings to `/app/report.json`. The file must be valid JSON containing
exactly these three fields:

- `total_requests` (integer): the total number of non-empty request lines in the log.
- `unique_ips` (integer): the number of distinct client IP addresses. The client
  IP is the first whitespace-separated field on each line.
- `top_path` (string): the single most frequently requested path — the path
  portion of the quoted HTTP request line (for example, `/index.html` from
  `"GET /index.html HTTP/1.1"`).

## Example output format

```json
{
  "total_requests": 123,
  "unique_ips": 7,
  "top_path": "/index.html"
}
```

## Success criteria

1. `/app/report.json` exists and contains a single valid JSON object.
2. `total_requests` equals the number of non-empty request lines in `/app/access.log`.
3. `unique_ips` equals the count of distinct client IP addresses in the log.
4. `top_path` equals the path with the highest request count.
