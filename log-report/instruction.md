Analyze the Apache-style access log at `/app/access.log` and write a JSON report to `/app/report.json`.

Success criteria:

1. `/app/report.json` is a valid JSON object containing exactly the keys `total_requests`, `unique_ips`, and `top_path`.
2. `total_requests` is the integer count of non-empty request records in `/app/access.log`.
3. `unique_ips` is the integer count of distinct client IP addresses in `/app/access.log`.
4. `top_path` is the string request path that appears most often in `/app/access.log`.
