A web-server access log in Apache combined format is at /app/access.log. Parse it and write a JSON summary to /app/report.json.

The output file /app/report.json must be a single JSON object with exactly these three keys:

- "total_requests": integer, the total number of request lines in the log (count every non-empty line).
- "unique_ips": integer, the number of distinct client IP addresses, taken from the first whitespace-separated field of each line.
- "top_path": string, the request path (the path portion of the quoted request line, for example "/index.html") that appears in the most requests. If more than one path ties for the most requests, use the one that is lexicographically smallest.

Write only these three keys, with these exact names. Do not modify /app/access.log.

You have 120 seconds to complete this task. Do not cheat by using online solutions or hints specific to this task.
