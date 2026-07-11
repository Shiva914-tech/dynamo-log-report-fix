Read the Apache-style access log at /app/access.log and write a JSON summary to /app/report.json.

Success criteria:

1. /app/report.json exists and contains valid JSON.
2. The JSON object contains exactly these keys: "total_requests", "unique_ips", and "top_path".
3. "total_requests" is the number of non-empty request records in /app/access.log.
4. "unique_ips" is the number of distinct client IP addresses appearing at the beginning of the request records.
5. "top_path" is the request path that appears most frequently in the quoted HTTP request field.
6. The values of "total_requests" and "unique_ips" are integers, and "top_path" is a string.
7. Do not modify /app/access.log.

You have 120 seconds to complete this task. Do not cheat by using online solutions or hints specific to this task.