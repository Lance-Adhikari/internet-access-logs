"""Build per-IP counters for repeated lookups."""


def count_by_ip(access_log):
    counts = {}
    for ip in access_log:
        if ip in counts:
            counts[ip] = counts[ip] + 1
        else:
            counts[ip] = 1
    return counts


def main():
    access_log = ["192.0.2.10", "192.0.2.20", "192.0.2.10",
                  "192.0.2.30", "192.0.2.10", "192.0.2.20"]
    counts = count_by_ip(access_log)
    print(counts)
    print("Number of requests:", counts["192.0.2.10"])
    # Each dictionary key represents one distinct IP address.
    print("Unique IP addresses:", len(counts))


if __name__ == "__main__":
    main()
