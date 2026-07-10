There is an access log at /app/access.log. Parse it and write a JSON report to /app/report.json with exactly these three fields:

1. total_requests: the total number of log lines (integer)
2. unique_ips: the number of distinct client IP addresses (integer)
3. top_path: the request path that appears most often (string, including leading slash)

Write the output as valid JSON to /app/report.json. Do not print the report elsewhere; only the file content will be checked.