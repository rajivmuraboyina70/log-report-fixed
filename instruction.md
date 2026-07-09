Read the Apache-style access log located at /app/access.log.

Write a JSON object to /app/report.json.

Success criteria:

1. The report is written to /app/report.json.
2. The report is valid JSON.
3. The report contains these fields:
   - total_requests
   - unique_ips
   - top_path
4. The values are computed from the contents of /app/access.log.