# Internet Access Logs and IP Addresses

Five Python examples for counting requests by IP address and maintaining counts within a sliding time window.

- `access_log_linear_search.py`: scan a log for one IP address.
- `ip_address_counter.py`: build request counts and count distinct IPs.
- `process_new_requests.py`: add requests up to the current time.
- `remove_expired_requests.py`: remove expired requests and zero counters.
- `access_log_sliding_window.py`: combine both steps using two forward-moving pointers.

Run any file with Python, for example `python access_log_sliding_window.py`. No extra packages are required.

The sliding-window example uses 10 seconds; set `window_size = 3600` for an hour. Logs must be sorted by time and updates must move forward. The active interval is `(now - window_size, now]`. Query a count with `counts.get(ip, 0)`, check activity with `counts.get(ip, 0) > 0`, and count active IPs with `len(counts)`.

Each entry is added and removed at most once. Processing n entries across q updates takes O(n + q) average time with average O(1) dictionary operations. A single update can process many entries. The examples use synthetic logs and Python dictionaries, not a custom hash table.
